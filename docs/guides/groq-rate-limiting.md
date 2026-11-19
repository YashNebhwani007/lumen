# Groq API Integration & Rate-Limiting Guide

Lumen leverages Groq's Language Processing Units (LPUs) for ultra-fast Llama 3.3 70B inference.
This guide outlines rate-limit management, token budgeting, and exponential backoff strategies.

## Groq Tier Constraints (Developer Free Tier)

- **Requests Per Minute (RPM)**: 30 requests/min
- **Tokens Per Minute (TPM)**: 6,000 tokens/min
- **Tokens Per Day (TPD)**: 500,000 tokens/day

## Mitigation & Retry Policies

1. **Context Truncation**: Inputs to `generate_summary` are capped at `SUMMARY_CHAR_LIMIT` (30,000 chars).
2. **Top-K Retrieval Bounds**: Top 5 chunks are retrieved, averaging ~2,500 prompt tokens total.
3. **Exponential Backoff**: When HTTP 429 is encountered, client applies randomized exponential backoff:
   `wait = base * (2 ** attempt) + uniform(0, 1)`
4. **Model Fallback**: Option to fall back to `llama-3.1-8b-instant` for ultra-high throughput loads.
