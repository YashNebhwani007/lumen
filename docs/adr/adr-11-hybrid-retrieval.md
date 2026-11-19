# ADR-11: Hybrid Dense-Sparse Retrieval Evaluation (BM25 + Dense)

## Status
Accepted

## Context
Dense vector embeddings excel at semantic similarity but occasionally miss exact keyword matches
such as product model numbers, acronyms, or specific alphanumeric codes present in technical manuals.

## Decision
1. Retain dense sentence-transformer embeddings as primary vector retrieval index.
2. Design hybrid retrieval interface preparing for reciprocal rank fusion (RRF) with BM25.
3. Keep default ChromaDB cosine distance metric with similarity threshold pruning.

## Consequences
- High semantic recall across paraphrase variations and conceptual questions.
- Clear migration path to integrate BM25 sparse search for domain-specific terminology.
- Preserves minimal dependency footprint and fast query execution (<10ms).
