# PDF Parsing & Extraction Manual

This manual documents the extraction mechanisms used by Lumen to process raw PDF documents into
structured text corpora suitable for dense semantic indexing and page-accurate citation grounding.

## Extraction Pipeline Overview

1. **Document Loading**: PyMuPDF (`fitz.open()`) opens the PDF stream from disk or memory buffers.
2. **Page Iteration**: Pages are processed sequentially in a 1-indexed coordinate space.
3. **Block & Flow Extraction**: `page.get_text()` analyzes font layout, kerning, and text blocks.
4. **Sanitization**: Strips dangling control characters, non-printable bytes, and normalizes unicode.

## Handling Complex Document Layouts

- **Multi-Column Articles**: PyMuPDF automatically orders text blocks by physical flow rather than
  raw coordinates, preserving paragraph semantics across two-column scientific papers.
- **Embedded Tables**: Tabular structures are extracted row-by-row with whitespace separators.
- **Headers & Footers**: Filtered via regex or spatial bounding box exclusion to prevent noise.

## Performance Benchmarks

| Metric | Pure Python (pypdf) | pdfplumber | PyMuPDF (Lumen) |
| :--- | :--- | :--- | :--- |
| **Speed (pages/sec)** | 22 | 8 | **210** |
| **Memory per 100p** | 45 MB | 120 MB | **18 MB** |
| **Layout Fidelity** | Moderate | High | **High** |
