"""
Unit tests for recursive character text chunking and metadata preservation.
"""

from backend.app.rag_pipeline import chunk_document


def test_chunk_document_basic() -> None:
    """Verify chunking splits long text into appropriate chunk sizes."""
    sample_pages = [
        {
            "page_number": 1,
            "text": "This is a sentence. " * 50,
            "filename": "test.pdf",
        }
    ]
    chunks = chunk_document(sample_pages, chunk_size=200, chunk_overlap=20)
    assert len(chunks) > 1
    for chunk in chunks:
        assert chunk["page_number"] == 1
        assert chunk["filename"] == "test.pdf"
        assert "chunk_id" in chunk
        assert len(chunk["text"]) <= 250


def test_chunk_document_empty() -> None:
    """Verify empty page input returns empty chunk list."""
    chunks = chunk_document([])
    assert chunks == []


def test_chunk_preserves_page_boundaries() -> None:
    """Verify each chunk strictly maintains its source page without page bleed."""
    pages = [
        {"page_number": 1, "text": "Alpha " * 40, "filename": "doc.pdf"},
        {"page_number": 2, "text": "Beta " * 40, "filename": "doc.pdf"},
    ]
    chunks = chunk_document(pages, chunk_size=100, chunk_overlap=10)
    p1_chunks = [c for c in chunks if c["page_number"] == 1]
    p2_chunks = [c for c in chunks if c["page_number"] == 2]

    assert len(p1_chunks) >= 1
    assert len(p2_chunks) >= 1
    for c in p1_chunks:
        assert "Alpha" in c["text"]
        assert "Beta" not in c["text"]
    for c in p2_chunks:
        assert "Beta" in c["text"]
        assert "Alpha" not in c["text"]
