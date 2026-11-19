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
