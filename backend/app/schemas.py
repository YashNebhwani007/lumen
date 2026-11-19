"""
Pydantic v2 schemas for request and response validation across the Lumen API.
"""

from typing import Any

from pydantic import BaseModel, Field


class DocumentSummary(BaseModel):
    """Structured executive summary of an analyzed document."""

    document_type: str = Field(
        ...,
        description="Identified document category (e.g., Research Paper, Legal, Financial).",
    )
    main_topics: list[str] = Field(
        default_factory=list,
        description="Key thematic topics identified in the document.",
    )
    key_findings: list[str] = Field(
        default_factory=list,
        description="Core quantitative or qualitative findings.",
    )
    one_line_summary: str = Field(
        ...,
        description="Single concise sentence encapsulating the entire document.",
    )


class PageChunk(BaseModel):
    """Represents a text chunk split from a document page."""

    chunk_id: str = Field(..., description="Unique UUID identifier for this chunk.")
    text: str = Field(..., description="Extracted chunk text content.")
    page_number: int = Field(..., ge=1, description="Source page number (1-indexed).")
    filename: str = Field(..., description="Original filename of the source document.")


class CitationSource(BaseModel):
    """Structured attribution for document citations."""

    page_number: int = Field(..., ge=1, description="Page number of the citation.")
    filename: str = Field(..., description="Document filename.")
    excerpt: str | None = Field(default=None, description="Optional text excerpt.")


class ChatRequest(BaseModel):
    """Payload for conversational Q&A queries."""

    query: str = Field(..., min_length=1, max_length=2000, description="User question.")
    session_id: str = Field(..., min_length=1, description="Target session identifier.")
    chat_history: list[dict[str, Any]] = Field(
        default_factory=list,
        description="Prior conversation turn history.",
    )


class ChatResponse(BaseModel):
    """Response payload containing generated answer and sources."""

    answer: str = Field(..., description="Model response grounded in document context.")
    sources: list[dict[str, Any]] = Field(
        default_factory=list,
        description="Referenced sources and page numbers.",
    )


class UploadResponse(BaseModel):
    """Response payload returned following PDF document ingestion."""

    session_id: str = Field(..., description="Unique session identifier.")
    summary: dict[str, Any] = Field(..., description="Structured document summary.")
    filename: str = Field(..., description="Original name of uploaded PDF.")
    page_count: int = Field(..., ge=0, description="Total pages processed.")
    chunk_count: int = Field(..., ge=0, description="Total vector chunks generated.")


class HealthResponse(BaseModel):
    """System health check and runtime model metadata."""

    status: str = Field(..., description="Operational status.")
    version: str = Field(..., description="Current API release version.")
    groq_model: str = Field(..., description="Configured Groq LLM model name.")
    embedding_model: str = Field(..., description="Configured local embedding model.")


class SessionInfoResponse(BaseModel):
    """Metadata describing documents stored in a session."""

    session_id: str = Field(..., description="Session identifier.")
    total_chunks: int = Field(..., ge=0, description="Total vector chunks stored.")
    files: list[str] = Field(
        default_factory=list,
        description="Filenames uploaded to session.",
    )
