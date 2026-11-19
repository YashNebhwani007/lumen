"""
RAG Pipeline — PDF parsing, text chunking, embedding, and retrieval.

Handles the full document ingestion flow:
  PDF file → page-level text → overlapping chunks → ChromaDB vectors

Each chunk preserves its source page number and filename for citation.
"""

import uuid
from pathlib import Path

import chromadb
import fitz  # PyMuPDF
from chromadb.utils import embedding_functions
from langchain_text_splitters import RecursiveCharacterTextSplitter

from .config import settings

# ── ChromaDB client (singleton, persistent) ─────────────────────
_chroma_client = chromadb.PersistentClient(path=settings.CHROMA_DIR)

# ── Embedding function (shared across collections) ──────────────
_embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name=settings.EMBEDDING_MODEL,
)


# ─────────────────────────────────────────────────────────────────
# 1. PDF Parsing
# ─────────────────────────────────────────────────────────────────
def parse_pdf(file_path: str) -> list[dict]:
    """
    Extract text from a PDF file, page by page.

    Returns:
        List of dicts: [{"page_number": 1, "text": "...", "filename": "..."}]
        Pages with no extractable text are skipped.
    """
    doc = fitz.open(file_path)
    filename = Path(file_path).name
    pages = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text().strip()
        if text:
            pages.append(
                {
                    "page_number": page_num + 1,  # 1-indexed
                    "text": text,
                    "filename": filename,
                }
            )

    doc.close()
    return pages


# ─────────────────────────────────────────────────────────────────
def parse_multiple_pdfs(file_paths: list[str]) -> list[dict]:
    """
    Parse multiple PDF documents into a unified list of page text dicts.

    Args:
        file_paths: List of absolute file paths to PDF documents.

    Returns:
        Consolidated list of page dictionaries with filenames and page numbers.
    """
    all_pages: list[dict] = []
    for fp in file_paths:
        pages = parse_pdf(fp)
        all_pages.extend(pages)
    return all_pages


def get_pdf_metadata(file_path: str) -> dict:
    """
    Extract core PDF metadata including page count, title, and author.

    Args:
        file_path: Path to target PDF file.

    Returns:
        Dict with page count, format, and embedded document metadata tags.
    """
    doc = fitz.open(file_path)
    meta = doc.metadata or {}
    page_count = len(doc)
    doc.close()
    return {
        "filename": Path(file_path).name,
        "page_count": page_count,
        "title": meta.get("title", ""),
        "author": meta.get("author", ""),
        "creator": meta.get("creator", ""),
        "producer": meta.get("producer", ""),
    }


def is_scanned_pdf(pages: list[dict], min_avg_chars: int = 50) -> bool:
    """
    Detect whether an ingested PDF appears to be a scanned document lacking text.

    Args:
        pages: Output list from parse_pdf().
        min_avg_chars: Minimum average characters per page expected for digital text.

    Returns:
        True if the document likely contains scanned images requiring OCR.
    """
    if not pages:
        return True
    total_chars = sum(len(p.get("text", "")) for p in pages)
    avg_chars = total_chars / len(pages)
    return avg_chars < min_avg_chars


# 2. Text Chunking
# ─────────────────────────────────────────────────────────────────
def chunk_document(
    pages: list[dict],
    chunk_size: int | None = None,
    chunk_overlap: int | None = None,
) -> list[dict]:
    """
    Split page-level text into overlapping chunks while preserving metadata.

    Allows runtime override of chunk_size and chunk_overlap for tuning.

    Returns:
        List of dicts: [{"text": "...", "page_number": N, "filename": "...", "chunk_id": "..."}]
    """
    effective_chunk_size = chunk_size or settings.CHUNK_SIZE
    effective_overlap = chunk_overlap or settings.CHUNK_OVERLAP

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=effective_chunk_size,
        chunk_overlap=effective_overlap,
        length_function=len,
        is_separator_regex=False,
    )

    chunks = []
    for page in pages:
        page_chunks = splitter.split_text(page["text"])
        for chunk_text in page_chunks:
            chunks.append(
                {
                    "text": chunk_text,
                    "page_number": page["page_number"],
                    "filename": page["filename"],
                    "chunk_id": str(uuid.uuid4()),
                }
            )

    return chunks


# ─────────────────────────────────────────────────────────────────
def get_or_create_session_collection(session_id: str):
    """
    Centralized collection factory ensuring consistent embedding and metadata binding.

    Args:
        session_id: Unique session identifier string.

    Returns:
        ChromaDB collection instance.
    """
    return _chroma_client.get_or_create_collection(
        name=f"session_{session_id}",
        embedding_function=_embedding_fn,
    )


# 3. Embedding & Storage
# ─────────────────────────────────────────────────────────────────
def embed_and_store(chunks: list[dict], session_id: str) -> int:
    """
    Embed text chunks and store them in a ChromaDB collection for this session.

    Uses ChromaDB's built-in SentenceTransformerEmbeddingFunction so
    embeddings are generated automatically on add() and query().

    Args:
        chunks:     Output of chunk_document()
        session_id: Unique session identifier

    Returns:
        Number of chunks stored.
    """
    collection = _chroma_client.get_or_create_collection(
        name=f"session_{session_id}",
        embedding_function=_embedding_fn,
    )

    if not chunks:
        return 0

    # ChromaDB add() expects parallel lists
    collection.add(
        ids=[c["chunk_id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        metadatas=[{"page_number": c["page_number"], "filename": c["filename"]} for c in chunks],
    )

    return len(chunks)


# ─────────────────────────────────────────────────────────────────
# 4. Semantic Retrieval
# ─────────────────────────────────────────────────────────────────
def retrieve(
    query: str,
    session_id: str,
    top_k: int | None = None,
    max_distance: float | None = None,
) -> list[dict]:
    """
    Retrieve the most relevant chunks for a query from the session's collection.

    Args:
        query:      User's question
        session_id: Session to search in
        top_k:      Number of results (defaults to settings.TOP_K)

    Returns:
        List of dicts: [{"text": "...", "page_number": N, "filename": "...", "distance": float}]
        Sorted by relevance (lowest distance first).
    """
    if top_k is None:
        top_k = settings.TOP_K

    collection_name = f"session_{session_id}"

    # Check if the collection exists
    existing = [c.name for c in _chroma_client.list_collections()]
    if collection_name not in existing:
        return []

    collection = _chroma_client.get_or_create_collection(
        name=collection_name,
        embedding_function=_embedding_fn,
    )

    # Ensure we don't request more results than available
    count = collection.count()
    if count == 0:
        return []
    effective_k = min(top_k, count)

    results = collection.query(
        query_texts=[query],
        n_results=effective_k,
    )

    # Unpack ChromaDB's nested list format
    retrieved = []
    for i in range(len(results["ids"][0])):
        dist = results["distances"][0][i] if results.get("distances") else None
        if max_distance is not None and dist is not None and dist > max_distance:
            continue
        retrieved.append(
            {
                "text": results["documents"][0][i],
                "page_number": results["metadatas"][0][i]["page_number"],
                "filename": results["metadatas"][0][i]["filename"],
                "distance": dist,
            }
        )

    return retrieved


# ─────────────────────────────────────────────────────────────────
# 5. Session Cleanup
# ─────────────────────────────────────────────────────────────────
def delete_session(session_id: str) -> bool:
    """
    Delete the ChromaDB collection for a session.

    Returns True if deleted, False if the collection didn't exist.
    """
    collection_name = f"session_{session_id}"
    existing = [c.name for c in _chroma_client.list_collections()]
    if collection_name not in existing:
        return False

    _chroma_client.delete_collection(name=collection_name)
    return True


def get_session_info(session_id: str) -> dict | None:
    """
    Get metadata about a session's stored documents.

    Returns dict with filenames and chunk counts, or None if session doesn't exist.
    """
    collection_name = f"session_{session_id}"
    existing = [c.name for c in _chroma_client.list_collections()]
    if collection_name not in existing:
        return None

    collection = _chroma_client.get_or_create_collection(
        name=collection_name,
        embedding_function=_embedding_fn,
    )

    count = collection.count()
    if count == 0:
        return {"total_chunks": 0, "files": []}

    # Get all metadata to extract unique filenames
    all_data = collection.get(include=["metadatas"])
    filenames = list({m["filename"] for m in all_data["metadatas"]})

    return {
        "total_chunks": count,
        "files": filenames,
    }
