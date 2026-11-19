# ADR-01: PyMuPDF vs PDFPlumber for High-Throughput Text Extraction

## Status
Accepted

## Context
Document intelligence in Lumen requires fast, dependable page-by-page text extraction from arbitrary
PDF documents (research papers, financial filings, technical specifications, and legal agreements).
We evaluated `PyPDF2`, `pdfplumber`, and `PyMuPDF` (`fitz`).

## Decision
1. Standardize on `PyMuPDF` (`fitz`) as the core PDF parsing engine.
2. Iterate through documents page-by-page, attaching 1-indexed page metadata to each raw text block.
3. Skip empty or image-only scanned pages without crashing the ingestion pipeline.

## Consequences
- PyMuPDF executes up to 10x-20x faster than pure-Python PDF extractors due to its C-based MuPDF backend.
- Accurate text layout preservation across multi-column academic and corporate documents.
- Clean page number boundaries preserved for downstream citation generation.
