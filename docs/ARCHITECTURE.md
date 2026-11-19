# Lumen Technical Architecture

Lumen provides an AI-powered document intelligence system designed for local PDF parsing,
high-density semantic vector indexing, and ultra-low-latency grounded conversational Q&A.

## High-Level Architecture

```text
[ Client (React 19 + Vite) ]
          │
          │ HTTP / REST (Multipart Upload, JSON Q&A)
          ▼
[ FastAPI Backend Application ]
   ├── Ingestion Pipeline
   │     ├── PyMuPDF Text Extractor (Page-level coordinate parsing)
   │     └── Recursive Character Text Splitter (500 char chunks, 50 overlap)
   ├── Vector Engine
   │     ├── Sentence-Transformers (all-MiniLM-L6-v2 embeddings)
   │     └── ChromaDB Persistent Storage (session_{session_id} collections)
   └── Inference Engine
         ├── Groq LPU Client (Llama 3.3 70B Versatile)
         └── Grounded Citation Formatter (Page attribution & parsing)
```

## Security & Isolation

- Every upload creates a isolated ChromaDB collection tagged by session UUID.
- Sessions and temporary files are purged via `DELETE /session/{session_id}`.
- Text parsing ignores active scripts and executable objects embedded in PDFs.
