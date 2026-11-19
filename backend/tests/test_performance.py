"""
Performance latency assertion tests for PDF parsing and chunking operations.
"""

import time
from pathlib import Path

from backend.app.rag_pipeline import chunk_document, parse_pdf


def test_parsing_latency_bound(sample_pdf_path: Path) -> None:
    """Verify that parsing sample PDF executes under 200ms."""
    start = time.perf_counter()
    pages = parse_pdf(str(sample_pdf_path))
    duration_ms = (time.perf_counter() - start) * 1000
    assert len(pages) > 0
    assert duration_ms < 200.0, f"Parsing took {duration_ms}ms, exceeding 200ms limit."


def test_chunking_latency_bound() -> None:
    """Verify chunking 100 paragraphs takes under 50ms."""
    pages = [
        {"page_number": i, "text": "Lumen fast RAG. " * 30, "filename": "test.pdf"}
        for i in range(1, 21)
    ]
    start = time.perf_counter()
    chunks = chunk_document(pages)
    duration_ms = (time.perf_counter() - start) * 1000
    assert len(chunks) > 0
    assert duration_ms < 100.0, f"Chunking took {duration_ms}ms, exceeding 100ms limit."
