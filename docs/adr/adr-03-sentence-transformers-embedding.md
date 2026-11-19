# ADR-03: Local Sentence-Transformers all-MiniLM-L6-v2 Embedding Model

## Status
Accepted

## Context
Generating dense vector embeddings for ingested text chunks requires balance between semantic
retrieval accuracy, inference latency, memory consumption, and external API cost.

## Decision
1. Deploy `all-MiniLM-L6-v2` locally via the `sentence-transformers` library and ChromaDB hooks.
2. Store weights locally without relying on remote embedding endpoints (e.g. OpenAI Ada/text-embedding-3).
3. Generate 384-dimensional dense vectors with cosine similarity metrics.

## Consequences
- Zero external embedding API cost and zero API quota exhaustion issues.
- Fast embedding calculation (~15ms per chunk on CPU, <2ms on GPU).
- Completely offline capable embedding step for strict document privacy.
