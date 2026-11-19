"""
Citations helper module — regex parsing and structured source extraction.
"""

import re
from typing import Any

# Regex pattern matching '📄 Source: Page X (filename.pdf)' or variations
CITATION_REGEX = re.compile(
    r"[📄Source:]*\s*Page\s+([0-9,\s]+)\s*\(([^)]+)\)",
    re.IGNORECASE,
)


def parse_citations(text: str) -> list[dict[str, Any]]:
    """
    Extract structured page and filename citations from LLM response text.

    Returns:
        List of dicts: [{"page_number": int, "filename": str}]
    """
    citations: list[dict[str, Any]] = []
    matches = CITATION_REGEX.findall(text)

    for pages_str, filename in matches:
        cleaned_filename = filename.strip()
        page_tokens = re.split(r"[,\s]+", pages_str.strip())
        for token in page_tokens:
            if token.isdigit():
                citations.append(
                    {
                        "page_number": int(token),
                        "filename": cleaned_filename,
                    }
                )

    return citations


def format_citation(page_number: int, filename: str) -> str:
    """Format single page reference into standard citation string."""
    return f"📄 Source: Page {page_number} ({filename})"
