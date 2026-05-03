<div align="center">

# ✦ Lumen

**AI-Powered Document Intelligence**

Upload PDFs → Get instant AI summaries → Chat with your documents

Every answer cites the exact page number. If it's not in the document, Lumen says so.

[Features](#features) · [Tech Stack](#tech-stack) · [Getting Started](#getting-started) · [API Reference](#api-reference) · [Roadmap](#roadmap)

</div>

---

## What is Lumen?

Lumen is a full-stack RAG (Retrieval-Augmented Generation) application that lets users upload PDF documents, receive structured AI-generated summaries, and then have a grounded conversation with their documents. The system uses semantic search to find relevant passages and a large language model to generate answers — always citing the exact page number the information came from. If the answer isn't in the document, Lumen explicitly says so instead of hallucinating.

---

## Features

- **📄 PDF Upload** — Drag-and-drop or browse. Supports multi-PDF sessions.
- **⚡ Instant AI Summary** — Structured overview: document type, main topics, key findings, and a one-line summary.
- **💬 Chat with Documents** — Ask natural language questions and get grounded answers.
- **📖 Page-Level Citations** — Every response cites the exact page(s) the information came from.
- **🚫 Anti-Hallucination** — Strict system prompt ensures the model says "I couldn't find this" rather than making things up.
- **🔒 Local Embeddings** — sentence-transformers runs locally; no data sent to third-party embedding APIs.
- **🧹 Session Management** — Create, query, and delete sessions via REST API.

---

## Tech Stack

### Backend
| Technology | Purpose |
|---|---|
| **FastAPI** | Async REST API server |
| **PyMuPDF (fitz)** | PDF text extraction, page by page |
| **LangChain** | `RecursiveCharacterTextSplitter` for text chunking |
| **sentence-transformers** | Local embeddings (`all-MiniLM-L6-v2`) |
| **ChromaDB** | Persistent vector storage and semantic search |
| **Groq** | Ultra-fast LLM inference (Llama 3.3 70B) |
| **Pydantic Settings** | Centralized, validated configuration |

### Frontend
| Technology | Purpose |
|---|---|
| **React** | UI framework |
| **Vite** | Build tool and dev server |
| **TailwindCSS v4** | Utility-first styling |
| Custom components | No UI libraries — fully hand-crafted |

---

## Architecture

```
┌────────────────────────────────────────────────────────┐
│                  React Frontend (Vite)                  │
│               http://localhost:5173                     │
└──────────────────────┬─────────────────────────────────┘
                       │ REST API
┌──────────────────────▼─────────────────────────────────┐
│                  FastAPI Backend                        │
│               http://localhost:8000                     │
│                                                        │
│  POST /upload  → PDF parse → chunk → embed → summarize │
│  POST /chat    → semantic search → LLM answer + cite   │
│  GET  /session → session metadata                      │
│  DELETE /session → cleanup vectors + files              │
└──────────┬──────────────────────┬──────────────────────┘
           │                      │
     ┌─────▼─────┐         ┌─────▼─────┐
     │  ChromaDB  │         │  Groq API  │
     │  (local)   │         │  (cloud)   │
     │  vectors   │         │ Llama 3.3  │
     └───────────┘         └───────────┘
```

---

## Getting Started

### Prerequisites

- **Python 3.11+**
- **Node.js 18+**
- A free **[Groq API key](https://console.groq.com/)**

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/lumen.git
cd lumen
```

### 2. Backend setup

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment
copy .env.example .env       # Windows
# cp .env.example .env       # macOS / Linux

# Edit .env and paste your Groq API key
# GROQ_API_KEY=gsk_your_key_here

# Start the server
uvicorn app.main:app --reload --port 8000
```

The API will be live at `http://localhost:8000` with interactive docs at `/docs`.

### 3. Frontend setup

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Open `http://localhost:5173` — upload a PDF and start chatting.

---

## API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Health check |
| `POST` | `/upload` | Upload PDF, get summary + session ID |
| `POST` | `/chat` | Ask a question (with session ID) |
| `GET` | `/session/{id}` | Get session metadata |
| `DELETE` | `/session/{id}` | Delete session data |

Full request/response schemas available at `http://localhost:8000/docs`.

---

## Project Structure

```
lumen/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI routes, CORS, error handling
│   │   ├── rag_pipeline.py      # PDF → chunks → embeddings → retrieval
│   │   ├── llm.py               # Groq API (summary + RAG chat)
│   │   └── config.py            # Pydantic settings
│   ├── requirements.txt
│   ├── .env.example
│   └── test_e2e.py              # End-to-end test script
├── frontend/
│   ├── src/
│   │   ├── App.jsx              # Main app (state machine: idle → uploading → ready)
│   │   ├── api.js               # Backend API client
│   │   ├── index.css            # Design system (dark theme, indigo accent)
│   │   └── components/
│   │       ├── Header.jsx
│   │       ├── UploadZone.jsx   # Drag & drop PDF upload
│   │       ├── Summary.jsx      # AI-generated summary sidebar
│   │       ├── ChatInterface.jsx# Chat with citations
│   │       ├── Message.jsx      # Chat bubbles + source badges
│   │       └── LoadingSpinner.jsx
│   ├── package.json
│   └── vite.config.js
├── .gitignore
└── README.md
```

---

## Roadmap

- [x] PDF text extraction with page-level metadata
- [x] Semantic chunking with overlap
- [x] Local embeddings (sentence-transformers)
- [x] Vector storage and retrieval (ChromaDB)
- [x] AI-powered structured summaries (Groq)
- [x] RAG chat with strict anti-hallucination
- [x] Page-level citations on every answer
- [x] Multi-PDF session support
- [x] React frontend with dark theme UI
- [ ] PDF viewer with highlighted source passages
- [ ] Export chat history as Markdown
- [ ] OCR support for scanned PDFs
- [ ] Streaming LLM responses
- [ ] User authentication and persistent sessions
- [ ] Deploy (Docker + cloud hosting)

---

## Resume Bullet

> **Lumen — AI Document Intelligence Platform** · Built a full-stack RAG application enabling users to upload PDFs, receive AI-generated structured summaries, and chat with documents using cited, page-level answers. Implemented a pipeline using PyMuPDF for extraction, LangChain for chunking, sentence-transformers for local embeddings, ChromaDB for vector search, and Groq (Llama 3.3 70B) for generation. Engineered strict anti-hallucination prompts ensuring the system refuses to answer when information is absent from the source. Frontend built with React, Vite, and TailwindCSS.

---

## License

MIT

---

<div align="center">
  <sub>Built with ☕ and curiosity</sub>
</div>
