# Architectural Decision Records (ADRs)

This directory documents the core architectural and design decisions adopted in Lumen.

| ADR | Title | Status |
| :--- | :--- | :--- |
| [ADR-01](adr-01-pymupdf-text-extraction.md) | PyMuPDF vs PDFPlumber for High-Throughput Extraction | Accepted |
| [ADR-02](adr-02-recursive-character-splitting.md) | Recursive Character Splitting with Page Boundaries | Accepted |
| [ADR-03](adr-03-sentence-transformers-embedding.md) | Local Sentence-Transformers Embedding Model | Accepted |
| [ADR-04](adr-04-chromadb-persistent-storage.md) | ChromaDB Persistent Storage vs In-Memory FAISS | Accepted |
| [ADR-05](adr-05-groq-llama-inference.md) | Groq Llama 3.3 70B Inference Engine | Accepted |
| [ADR-06](adr-06-anti-hallucination-prompt-guards.md) | Anti-Hallucination Prompt Constraints and Refusals | Accepted |
| [ADR-07](adr-07-page-level-citations.md) | Page-Level Citation Format and Source Attribution | Accepted |
| [ADR-08](adr-08-session-isolation-lifecycle.md) | Session-Based Collection Isolation and Cleanup | Accepted |
| [ADR-09](adr-09-async-ingestion-offloading.md) | FastAPI Async Background Task Offloading | Accepted |
| [ADR-10](adr-10-react-vite-frontend.md) | React Vite Frontend Architecture & Tailwind v4 | Accepted |
| [ADR-11](adr-11-hybrid-retrieval.md) | Hybrid Dense-Sparse Retrieval Evaluation | Accepted |
| [ADR-12](adr-12-multi-pdf-session-namespaces.md) | Multi-PDF Session Namespace Partition Strategy | Accepted |
| [ADR-13](adr-13-streaming-response-protocol.md) | Streaming Response Protocol (SSE vs WebSockets) | Accepted |
| [ADR-14](adr-14-file-size-memory-limits.md) | File Size Bounds and Memory Leak Mitigation | Accepted |
| [ADR-15](adr-15-pdf-sanitization-security.md) | Secure PDF Sanitization and Script Disarming | Accepted |
| [ADR-16](adr-16-ocr-fallback-strategy.md) | Automated OCR Fallback for Scanned Documents | Accepted |
| [ADR-17](adr-17-cross-encoder-reranking.md) | Cross-Encoder Re-Ranking Trade-Offs and Latency | Accepted |
| [ADR-18](adr-18-ephemeral-session-ttl.md) | Ephemeral Session Expiry and Vector Eviction TTL | Accepted |
| [ADR-19](adr-19-optimistic-ui-caching.md) | Client-Side State Caching and Optimistic UI | Accepted |
| [ADR-20](adr-20-ragas-evaluation-framework.md) | Evaluation Harness Using Ragas Metrics | Accepted |
