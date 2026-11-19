# ADR-16: Automated OCR Fallback Using Tesseract for Scanned Documents

## Status
Accepted

## Context
Scanned PDFs containing scanned images or photos of documents contain no extractable digital text,
causing naive text extractors to return empty pages and fail quietly.

## Decision
1. Implement heuristic scanned PDF detection based on average characters per page (`is_scanned_pdf`).
2. Return explicit advisory warnings when a document contains zero or minimal digital text.
3. Establish architectural plug-in points for Tesseract OCR / EasyOCR background processing.

## Consequences
- Immediate transparency: users are informed when an uploaded PDF is scanned and needs OCR.
- Avoids silent retrieval failures where empty vector collections yield empty answers.
- Modular foundation for adding optional OCR worker containers without bloating base images.
