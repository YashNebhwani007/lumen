# Changelog

All notable changes to Lumen are documented in this file.

## [1.1.0] - 2026-11-19

### Added
- Lumen Command-Line Interface (`lumen`) supporting `parse`, `summarize`, `ask`, and `verify-env`.
- Comprehensive backend test suite with 34+ unit and integration tests across all pipeline modules.
- 20 Architectural Decision Records (ADRs 01–20) detailing core architectural rationale.
- 11 Technical Guides covering PDF parsing, chunking, local embeddings, and deployment.
- Production multi-stage Docker and Docker Compose orchestration manifests.
- Automated GitHub Actions CI workflows for backend test suites and frontend builds.
- Dedicated `schemas.py`, `citations.py`, and `prompts.py` modules.

### Changed
- Refactored ChromaDB collection access to use centralized connection factory.
- Upgraded request latency measurement middleware with `X-Process-Time-Ms` response header.
- Added strict Pydantic v2 schemas and validation bounds across REST API endpoints.

## [1.0.0] - 2026-11-19

### Initial Release
- Core PDF document ingestion and text extraction with PyMuPDF.
- Dense semantic vector search with ChromaDB and `all-MiniLM-L6-v2`.
- High-speed conversational Q&A and structured summarization powered by Groq Llama 3.3 70B.
- React 19 single-page user interface with TailwindCSS v4 styling.
