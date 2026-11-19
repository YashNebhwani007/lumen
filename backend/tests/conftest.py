"""
Pytest fixtures for Lumen backend test suite.
"""

from collections.abc import Generator
from pathlib import Path

import fitz
import pytest
from fastapi.testclient import TestClient

from backend.app.main import app


@pytest.fixture(scope="session")
def client() -> Generator[TestClient, None, None]:
    """FastAPI test client fixture."""
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def sample_pdf_path(tmp_path: Path) -> Path:
    """Generate a temporary valid multi-page PDF document for parsing tests."""
    pdf_file = tmp_path / "sample_doc.pdf"
    doc = fitz.open()

    p1 = doc.new_page()
    p1.insert_text((50, 72), "Title: Quantum Computing Overview\nSection 1: Superposition.")

    p2 = doc.new_page()
    p2.insert_text((50, 72), "Section 2: Entanglement and quantum gates.")

    # Page 3 is blank
    doc.new_page()

    doc.save(str(pdf_file))
    doc.close()
    return pdf_file


@pytest.fixture
def empty_pdf_path(tmp_path: Path) -> Path:
    """Generate an empty PDF document with blank pages."""
    pdf_file = tmp_path / "empty_doc.pdf"
    doc = fitz.open()
    doc.new_page()
    doc.save(str(pdf_file))
    doc.close()
    return pdf_file
