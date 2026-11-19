"""
Lumen — FastAPI Application

REST API for uploading PDFs, generating AI summaries, and chatting
with documents using RAG (Retrieval-Augmented Generation).

Every answer cites the exact page number it came from.
"""

import os
import uuid
import shutil
import time
import logging
from pathlib import Path

import aiofiles
from fastapi import FastAPI, File, UploadFile, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .config import settings
from . import rag_pipeline
from . import llm


# ── Logging ─────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s │ %(name)-20s │ %(levelname)-7s │ %(message)s",
)
logger = logging.getLogger("lumen")


# ── App ─────────────────────────────────────────────────────────
app = FastAPI(
    title="Lumen",
    description="AI-Powered Document Intelligence Platform with Grounded Citations.",
    version="1.0.0",
)

# CORS — allow the Vite frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def add_process_time_and_log(request: Request, call_next):
    """Log incoming HTTP request method/path and record execution latency header."""
    start_time = time.perf_counter()
    response = await call_next(request)
    duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
    response.headers["X-Process-Time-Ms"] = str(duration_ms)
    logger.info(
        f"{request.method} {request.url.path} → {response.status_code} ({duration_ms}ms)"
    )
    return response


# ── Global Exception Handlers ───────────────────────────────────
@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    """Handle validation and business logic ValueErrors."""
    logger.warning(f"ValueError at {request.url.path}: {exc}")
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc), "error_type": "ValueError"},
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    """Fallback handler for uncaught server errors."""
    logger.error(f"Unhandled server error at {request.url.path}: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "detail": "An unexpected error occurred during processing.",
            "error_type": type(exc).__name__,
        },
    )


# ── Ensure directories exist ────────────────────────────────────
Path(settings.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
Path(settings.CHROMA_DIR).mkdir(parents=True, exist_ok=True)


# ─────────────────────────────────────────────────────────────────
# Request / Response Models
# ─────────────────────────────────────────────────────────────────
class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=2000)
    session_id: str = Field(..., min_length=1)
    chat_history: list[dict] = Field(default_factory=list)


class ChatResponse(BaseModel):
    answer: str
    sources: list[dict]


class UploadResponse(BaseModel):
    session_id: str
    summary: dict
    filename: str
    page_count: int
    chunk_count: int


class HealthResponse(BaseModel):
    status: str
    version: str
    groq_model: str
    embedding_model: str


class SessionInfoResponse(BaseModel):
    session_id: str
    total_chunks: int
    files: list[str]


# ─────────────────────────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────────────────────────

@app.get("/", tags=["General"])
async def root_index() -> dict[str, str]:
    """Root endpoint returning service identity and status."""
    return {
        "service": "Lumen Document Intelligence API",
        "status": "online",
        "version": "1.0.0",
        "docs_url": "/docs",
    }


@app.get("/health", response_model=HealthResponse, tags=["General"])
async def health_check() -> dict[str, str]:
    """Health check endpoint returning service status, version, and model configurations."""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "groq_model": settings.GROQ_MODEL,
        "embedding_model": settings.EMBEDDING_MODEL,
    }


@app.post("/upload", response_model=UploadResponse)
async def upload_pdf(
    file: UploadFile = File(...),
    session_id: str | None = None,
):
    """
    Upload a PDF document and process it through the RAG pipeline.

    - If `session_id` is not provided, a new session is created.
    - If `session_id` IS provided, the PDF is added to the existing session
      (multi-PDF support).

    Returns the session ID, AI-generated summary, and document metadata.
    """
    # ── Validate file ────────────────────────────────────────
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided.")

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are accepted. Please upload a .pdf file.",
        )

    # ── Session ID ───────────────────────────────────────────
    is_new_session = session_id is None
    if is_new_session:
        session_id = str(uuid.uuid4())

    # ── Save file to disk (streamed) ─────────────────────────
    session_dir = Path(settings.UPLOAD_DIR) / session_id
    session_dir.mkdir(parents=True, exist_ok=True)
    file_path = session_dir / file.filename

    try:
        async with aiofiles.open(str(file_path), "wb") as buffer:
            while chunk := await file.read(1024 * 1024):  # 1 MB chunks
                await buffer.write(chunk)
    except Exception as e:
        logger.error(f"Failed to save uploaded file: {e}")
        raise HTTPException(status_code=500, detail="Failed to save uploaded file.")

    logger.info(f"📁 Saved: {file.filename} → session {session_id}")

    # ── RAG Pipeline ─────────────────────────────────────────
    try:
        # 1. Parse PDF → pages
        pages = rag_pipeline.parse_pdf(str(file_path))
        if not pages:
            raise HTTPException(
                status_code=400,
                detail="Could not extract any text from this PDF. It may be scanned/image-based.",
            )
        page_count = len(pages)
        logger.info(f"📄 Parsed {page_count} pages from {file.filename}")

        # 2. Chunk pages
        chunks = rag_pipeline.chunk_document(pages)
        logger.info(f"✂️  Created {len(chunks)} chunks")

        # 3. Embed & store in ChromaDB
        chunk_count = rag_pipeline.embed_and_store(chunks, session_id)
        logger.info(f"🧠 Stored {chunk_count} embeddings in session {session_id}")

        # 4. Generate summary
        full_text = "\n\n".join(p["text"] for p in pages)
        summary = llm.generate_summary(full_text)
        logger.info(f"📝 Summary generated for {file.filename}")

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Pipeline error: {e}")
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

    return UploadResponse(
        session_id=session_id,
        summary=summary,
        filename=file.filename,
        page_count=page_count,
        chunk_count=chunk_count,
    )


@app.post("/chat", response_model=ChatResponse)
async def chat_with_document(request: ChatRequest):
    """
    Ask a question about the uploaded document(s).

    The answer is grounded in the document content and always cites
    the exact page number it came from. If the answer isn't found,
    the system explicitly says so.
    """
    # ── Verify session exists ────────────────────────────────
    session_info = rag_pipeline.get_session_info(request.session_id)
    if session_info is None:
        raise HTTPException(
            status_code=404,
            detail=f"Session '{request.session_id}' not found. Please upload a document first.",
        )

    # ── Retrieve relevant chunks ─────────────────────────────
    retrieved_chunks = rag_pipeline.retrieve(
        query=request.query,
        session_id=request.session_id,
    )

    logger.info(
        f"🔍 Retrieved {len(retrieved_chunks)} chunks for query: "
        f"'{request.query[:60]}...' (session {request.session_id[:8]}...)"
    )

    # ── Generate answer ──────────────────────────────────────
    try:
        answer = llm.generate_answer(
            query=request.query,
            retrieved_chunks=retrieved_chunks,
            chat_history=request.chat_history,
        )
    except Exception as e:
        logger.error(f"LLM error: {e}")
        raise HTTPException(status_code=500, detail=f"Answer generation failed: {str(e)}")

    # ── Build source list ────────────────────────────────────
    sources = [
        {
            "page_number": chunk["page_number"],
            "filename": chunk["filename"],
            "text_snippet": chunk["text"][:150] + "..." if len(chunk["text"]) > 150 else chunk["text"],
        }
        for chunk in retrieved_chunks
    ]

    return ChatResponse(answer=answer, sources=sources)


@app.get("/session/{session_id}", response_model=SessionInfoResponse)
async def get_session(session_id: str):
    """Get information about a session (files uploaded, chunk count)."""
    session_info = rag_pipeline.get_session_info(session_id)
    if session_info is None:
        raise HTTPException(
            status_code=404,
            detail=f"Session '{session_id}' not found.",
        )

    return SessionInfoResponse(
        session_id=session_id,
        total_chunks=session_info["total_chunks"],
        files=session_info["files"],
    )


@app.delete("/session/{session_id}")
async def delete_session(session_id: str):
    """
    Delete a session — removes the ChromaDB collection and uploaded files.
    """
    # Delete ChromaDB collection
    deleted = rag_pipeline.delete_session(session_id)

    # Delete uploaded files
    session_dir = Path(settings.UPLOAD_DIR) / session_id
    if session_dir.exists():
        shutil.rmtree(session_dir)

    if not deleted and not session_dir.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Session '{session_id}' not found.",
        )

    logger.info(f"🗑️  Deleted session {session_id}")
    return {"detail": f"Session '{session_id}' deleted successfully."}
