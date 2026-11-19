"""
Unit tests for Pydantic request and response schema models.
"""

import pytest
from pydantic import ValidationError

from backend.app.schemas import ChatRequest, ChatResponse


def test_chat_request_valid() -> None:
    """Verify valid ChatRequest model instantiates properly."""
    req = ChatRequest(query="What is the revenue?", session_id="sess_123")
    assert req.query == "What is the revenue?"
    assert req.session_id == "sess_123"
    assert req.chat_history == []


def test_chat_request_empty_query_fails() -> None:
    """Verify empty query string triggers Pydantic validation error."""
    with pytest.raises(ValidationError):
        ChatRequest(query="", session_id="sess_123")


def test_chat_response_serialization() -> None:
    """Verify ChatResponse model serialization to dictionary."""
    resp = ChatResponse(
        answer="The revenue is $5M.",
        sources=[{"page_number": 1, "filename": "report.pdf"}],
    )
    dumped = resp.model_dump()
    assert dumped["answer"] == "The revenue is $5M."
    assert len(dumped["sources"]) == 1


def test_document_summary_defaults() -> None:
    """Verify DocumentSummary handles default empty list fields."""
    from backend.app.schemas import DocumentSummary

    doc = DocumentSummary(
        document_type="Report",
        one_line_summary="A short report.",
    )
    assert doc.main_topics == []
    assert doc.key_findings == []


def test_page_chunk_validation() -> None:
    """Verify PageChunk validates page_number >= 1."""
    from backend.app.schemas import PageChunk

    chunk = PageChunk(
        chunk_id="chunk_uuid_1",
        text="Sample text content",
        page_number=2,
        filename="test.pdf",
    )
    assert chunk.page_number == 2

    with pytest.raises(ValidationError):
        PageChunk(
            chunk_id="chunk_uuid_2",
            text="Text",
            page_number=0,  # Must be >= 1
            filename="test.pdf",
        )


def test_session_info_response() -> None:
    """Verify SessionInfoResponse schema model."""
    from backend.app.schemas import SessionInfoResponse

    info = SessionInfoResponse(
        session_id="session_xyz",
        total_chunks=15,
        files=["doc1.pdf", "doc2.pdf"],
    )
    assert info.total_chunks == 15
    assert len(info.files) == 2
