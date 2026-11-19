# ADR-06: Anti-Hallucination Prompt Constraints and Explicit Refusals

## Status
Accepted

## Context
LLMs tend to hallucinate or extrapolate beyond provided document context when asked questions
outside the document's scope, leading to inaccurate answers in critical business domains.

## Decision
1. Inject strict negative constraints in the system prompt:
   - "ONLY use information from the provided context chunks. Do not use prior knowledge."
   - "If the answer is NOT found in the context chunks, respond EXACTLY with:
     'I couldn't find this information in the document.'"
2. Enforce explicit page citations in the system prompt format `📄 Source: Page X (filename.pdf)`.
3. Set low temperature ($T=0.1$) to inhibit exploratory generation.

## Consequences
- Hallucination rates drop dramatically on unmentioned entities and out-of-domain queries.
- Clear and predictable user experience when documents do not contain requested information.
- Zero speculative claims without verifiable document citations.
