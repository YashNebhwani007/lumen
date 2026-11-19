"""
Unit tests for PDF parsing and page text extraction using PyMuPDF.
"""

from pathlib import Path

from backend.app.rag_pipeline import (
    get_pdf_metadata,
    is_scanned_pdf,
    parse_pdf,
)


def test_parse_pdf_extracts_text(sample_pdf_path: Path) -> None:
    """Verify text extraction and page numbering on multi-page PDF."""
    pages = parse_pdf(str(sample_pdf_path))
    # Blank page 3 should be skipped
    assert len(pages) == 2
    assert pages[0]["page_number"] == 1
    assert "Quantum Computing Overview" in pages[0]["text"]
    assert pages[0]["filename"] == "sample_doc.pdf"
    assert pages[1]["page_number"] == 2
    assert "Entanglement" in pages[1]["text"]


def test_parse_pdf_empty(empty_pdf_path: Path) -> None:
    """Verify parsing an empty PDF returns an empty list."""
    pages = parse_pdf(str(empty_pdf_path))
    assert len(pages) == 0


def test_get_pdf_metadata(sample_pdf_path: Path) -> None:
    """Verify document page count and filename in metadata extraction."""
    meta = get_pdf_metadata(str(sample_pdf_path))
    assert meta["filename"] == "sample_doc.pdf"
    assert meta["page_count"] == 3


def test_is_scanned_pdf_detection(sample_pdf_path: Path) -> None:
    """Verify non-scanned PDF with text returns False."""
    pages = parse_pdf(str(sample_pdf_path))
    assert not is_scanned_pdf(pages, min_avg_chars=10)
    assert is_scanned_pdf([])
