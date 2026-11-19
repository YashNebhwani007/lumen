# ADR-04: ChromaDB Persistent Vector Storage vs In-Memory FAISS

## Status
Accepted

## Context
Lumen requires vector storage to store chunk embeddings, metadata (page numbers, filenames), and
support cosine/L2 distance search. We compared in-memory FAISS indices with ChromaDB.

## Decision
1. Standardize on ChromaDB `PersistentClient` with SQLite and DuckDB/HNSW vector indices.
2. Partition collections dynamically by session ID (`session_{session_id}`).
3. Persist vector embeddings to disk (`./chroma_db`) across application reboots.

## Consequences
- Easy session lifecycle management: dropping a collection is a single atomic ChromaDB operation.
- Metadata querying and retrieval filtering directly supported natively.
- No need to maintain manual index serialization or separate metadata key-value mappings.
