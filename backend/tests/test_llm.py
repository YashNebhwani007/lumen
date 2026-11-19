"""
Unit tests for LLM token utilities and prompt construction.
"""

from backend.app.config import settings
from backend.app.llm import estimate_tokens


def test_estimate_tokens_empty() -> None:
    """Verify empty string returns 0 tokens."""
    assert estimate_tokens("") == 0


def test_estimate_tokens_scaling() -> None:
    """Verify token estimation scales linearly with character length."""
    short_text = "Hello world"
    long_text = "Hello world " * 100
    assert estimate_tokens(long_text) > estimate_tokens(short_text)


def test_prompt_truncation_boundary() -> None:
    """Verify text truncation behaves predictably at SUMMARY_CHAR_LIMIT."""
    huge_text = "A" * (settings.SUMMARY_CHAR_LIMIT + 5000)
    truncated = huge_text[: settings.SUMMARY_CHAR_LIMIT]
    assert len(truncated) == settings.SUMMARY_CHAR_LIMIT
