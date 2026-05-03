"""
Centralized configuration for AIDocMind backend.
All settings are loaded from environment variables / .env file
and validated at startup via pydantic-settings.
"""

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


# Resolve paths relative to the backend/ directory
_BACKEND_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Application settings — validated at import time."""

    model_config = SettingsConfigDict(
        env_file=str(_BACKEND_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ── Groq LLM ────────────────────────────────────────────────
    GROQ_API_KEY: str
    GROQ_MODEL: str = "llama-3.3-70b-versatile"

    # ── Embedding ───────────────────────────────────────────────
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"

    # ── Chunking ────────────────────────────────────────────────
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50

    # ── Retrieval ───────────────────────────────────────────────
    TOP_K: int = 4

    # ── Storage paths ───────────────────────────────────────────
    CHROMA_DIR: str = str(_BACKEND_DIR / "chroma_data")
    UPLOAD_DIR: str = str(_BACKEND_DIR / "uploads")

    # ── Summary ─────────────────────────────────────────────────
    SUMMARY_CHAR_LIMIT: int = 3000


# Singleton — import this everywhere
settings = Settings()
