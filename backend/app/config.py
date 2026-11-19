"""
Centralized configuration for Lumen backend.
All settings are loaded from environment variables / .env file
and validated at startup via pydantic-settings.
"""

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve paths relative to the backend/ directory
_BACKEND_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Application settings — validated at import time."""

    model_config = SettingsConfigDict(
        env_file=(str(_BACKEND_DIR / ".env"), str(_BACKEND_DIR.parent / ".env")),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ── Groq LLM ────────────────────────────────────────────────
    GROQ_API_KEY: str = Field(
        default="",
        description="Groq API key for Llama inference (https://console.groq.com)",
    )
    GROQ_MODEL: str = Field(
        default="llama-3.3-70b-versatile",
        description="Groq model ID for chat and structured summarization",
    )

    # ── Embedding ───────────────────────────────────────────────
    EMBEDDING_MODEL: str = Field(
        default="all-MiniLM-L6-v2",
        description="Local sentence-transformers embedding model name",
    )

    # ── Chunking ────────────────────────────────────────────────
    CHUNK_SIZE: int = Field(
        default=500,
        ge=50,
        le=4000,
        description="Maximum character length per document chunk",
    )
    CHUNK_OVERLAP: int = Field(
        default=50,
        ge=0,
        le=500,
        description="Character overlap between consecutive chunks",
    )

    # ── Retrieval ───────────────────────────────────────────────
    TOP_K: int = Field(
        default=4,
        ge=1,
        le=20,
        description="Number of most relevant context chunks to retrieve",
    )

    # ── Storage paths ───────────────────────────────────────────
    CHROMA_DIR: str = Field(
        default=str(_BACKEND_DIR / "chroma_data"),
        description="Local persistent directory for ChromaDB vector store",
    )
    UPLOAD_DIR: str = Field(
        default=str(_BACKEND_DIR / "uploads"),
        description="Local temporary storage directory for uploaded PDF files",
    )

    # ── Summary ─────────────────────────────────────────────────
    SUMMARY_CHAR_LIMIT: int = Field(
        default=3000,
        ge=500,
        le=20000,
        description="Character truncation limit passed to executive summarizer",
    )


# Singleton — import this everywhere
settings = Settings()
