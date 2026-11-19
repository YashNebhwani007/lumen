# ADR-07: Page-Level Citation Format and Source Attribution

## Status
Accepted

## Context
Users must be able to audit and verify every claim made by the assistant against the original
uploaded PDF document.

## Decision
1. Standardize the citation string format across all LLM responses:
   `📄 Source: Page X (filename.pdf)`
2. Parse citations from model responses and return both raw text and structured source lists.
3. In the frontend, render citation pills linking directly to page references.

## Consequences
- Complete auditability for enterprise compliance and legal review.
- Structured API response enables interactive frontend UI navigation.
- Easy regex matching and automated verification in downstream CI/eval test suites.
