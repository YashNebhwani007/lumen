# Lumen: AI Document Intelligence Platform

[![Backend CI](https://github.com/YashNebhwani007/lumen/actions/workflows/backend-ci.yml/badge.svg)](https://github.com/YashNebhwani007/lumen/actions)
[![Frontend CI](https://github.com/YashNebhwani007/lumen/actions/workflows/frontend-ci.yml/badge.svg)](https://github.com/YashNebhwani007/lumen/actions)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19-61DAFB.svg)](https://react.dev/)
[![Version](https://img.shields.io/badge/release-v1.1.0-emerald.svg)](CHANGELOG.md)

Lumen is a modern document intelligence platform designed to extract, summarize, and converse
with complex PDF documents with grounded, page-accurate citations.

---

## Key Features

- **Blazing Fast Ingestion**: PyMuPDF extraction parses dense multi-column PDFs in milliseconds.
- **Zero-Cost Embeddings**: Local 384-dimensional dense vectors via `all-MiniLM-L6-v2`.
- **Ultra-Low Latency Inference**: Powered by Groq's Language Processing Units running Llama 3.3 70B.
- **Strict Grounding**: Zero hallucination guarantees with verbatim page-accurate citation badges.
- **Terminal & Web UI**: Includes both a React 19 web app and the `lumen` command-line utility.
- **Full Architecture Documentation**: Complete suite of 20 ADRs and 11 engineering guides.

---

## Quick Start

### 1. Setup Environment
```bash
git clone https://github.com/YashNebhwani007/lumen.git
cd lumen
cp .env.example .env
# Add your GROQ_API_KEY in .env
```

### 2. Run with Docker Compose
```bash
docker compose up --build
```
Access the web application at `http://localhost:5173` and the API at `http://localhost:8000`.

### 3. CLI Usage
```bash
pip install -e .
lumen parse sample.pdf
lumen summarize sample.pdf
lumen ask sample.pdf -q "What are the primary conclusions?"
```

---

## Documentation

- [System Architecture](docs/ARCHITECTURE.md)
- [Architectural Decision Records (ADRs 01–20)](docs/adr/README.md)
- [CLI User Manual](docs/guides/cli-manual.md)
- [REST API Reference](docs/guides/rest-api-reference.md)
- [Contributing Guide](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
