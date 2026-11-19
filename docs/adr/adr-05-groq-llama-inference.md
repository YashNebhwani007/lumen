# ADR-05: Groq Llama 3.3 70B Inference Engine for Ultra-Low Latency

## Status
Accepted

## Context
Interactive document intelligence requires near-instantaneous synthesis of retrieved context chunks.
Traditional cloud LLM providers exhibit latency between 1.5s to 4.0s for 70B parameter models.

## Decision
1. Standardize on Groq API running `llama-3.3-70b-versatile` on Language Processing Units (LPUs).
2. Set temperature to 0.1 for high determinism and faithful document context synthesis.
3. Configure JSON mode for document summarization tasks and markdown mode for conversational Q&A.

## Consequences
- Token generation speeds exceeding 250 tokens/second, dropping round-trip latency to <500ms.
- 70B parameter reasoning capability ensures deep comprehension of complex technical literature.
- Requires reliable fallback handling when Groq API rate limits (TPM/RPM) are encountered.
