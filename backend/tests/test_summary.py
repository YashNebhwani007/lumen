"""
Unit tests for summary JSON parsing and token estimation.
"""

from backend.app.llm import estimate_tokens
from backend.app.schemas import DocumentSummary


def test_estimate_tokens() -> None:
    """Verify heuristic token estimation."""
    assert estimate_tokens("") == 0
    assert estimate_tokens("Hello world") >= 1
    text = "a" * 400
    assert estimate_tokens(text) == 100


def test_document_summary_model() -> None:
    """Verify DocumentSummary schema serialization and field validation."""
    summary_data = {
        "document_type": "Technical Specification",
        "main_topics": ["Architecture", "Deployment"],
        "key_findings": ["Zero-downtime upgrades supported"],
        "one_line_summary": "Specification for distributed high-availability system.",
    }
    summary = DocumentSummary(**summary_data)
    assert summary.document_type == "Technical Specification"
    assert len(summary.main_topics) == 2
    assert summary.model_dump()["one_line_summary"] == summary_data["one_line_summary"]
