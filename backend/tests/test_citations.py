"""
Unit tests for citation parsing and source string formatting.
"""

from backend.app.citations import format_citation, parse_citations


def test_parse_single_citation() -> None:
    """Verify parsing single page source citation."""
    text = "Quantum computers use superposition.\n\n📄 Source: Page 3 (quantum_intro.pdf)"
    citations = parse_citations(text)
    assert len(citations) == 1
    assert citations[0]["page_number"] == 3
    assert citations[0]["filename"] == "quantum_intro.pdf"


def test_parse_multiple_citations() -> None:
    """Verify parsing citations across multiple pages and documents."""
    text = (
        "First claim.\n"
        "📄 Source: Page 1, 2 (intro.pdf)\n"
        "Second claim.\n"
        "📄 Source: Page 5 (appendix.pdf)"
    )
    citations = parse_citations(text)
    assert len(citations) == 3
    pages = [c["page_number"] for c in citations]
    assert 1 in pages
    assert 2 in pages
    assert 5 in pages


def test_format_citation() -> None:
    """Verify standard formatting string output."""
    formatted = format_citation(4, "report.pdf")
    assert formatted == "📄 Source: Page 4 (report.pdf)"
