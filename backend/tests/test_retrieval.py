"""
Unit tests for ChromaDB retrieval distance filtering and scoring.
"""

from backend.app.rag_pipeline import retrieve


def test_retrieve_from_nonexistent_session() -> None:
    """Verify retrieval returns empty list when session collection does not exist."""
    results = retrieve("any query", session_id="missing-nonexistent-session-id")
    assert results == []
    assert isinstance(results, list)
