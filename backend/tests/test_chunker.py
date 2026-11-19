"""
Unit tests for recursive character text chunking and metadata preservation.
"""

from backend.app.rag_pipeline import chunk_document


def test_chunk_document_basic() -> None:
    """Verify chunking splits long text into appropriate chunk sizes."""
    sample_pages = [{
        "page_number": 1,
        "text": "This is a sentence. " * 50,
        "filename": "test.pdf",
    }]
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
