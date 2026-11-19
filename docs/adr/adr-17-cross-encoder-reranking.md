# ADR-17: Cross-Encoder Re-Ranking Trade-Offs and Latency Impact

## Status
Accepted

## Context
Bi-encoder vector search retrieves top-k candidates rapidly, but deep semantic relevance can be
further refined using cross-encoder re-ranking models (e.g. `bge-reranker-base`).

## Decision
1. Evaluate re-ranking latency overhead (~80ms) against retrieval quality on 500-character chunks.
2. Standardize on top-k=5 candidate retrieval with cosine distance thresholding as default baseline.
3. Architecture provides hook for optional cross-encoder re-ranking in high-precision enterprise tiers.

## Consequences
- Baseline query latency stays under 100ms total, maximizing conversational responsiveness.
- Modular reranker interface allows drop-in activation when dataset complexity warrants it.
