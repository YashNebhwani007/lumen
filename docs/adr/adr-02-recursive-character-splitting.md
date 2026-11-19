# ADR-02: Recursive Character Text Splitting with Page Boundary Preservation

## Status
Accepted

## Context
Standard naive token chunking often slices text mid-sentence or mid-paragraph, destroying syntactic
coherence. Furthermore, slicing across page boundaries makes deterministic page citations ambiguous
and error-prone.

## Decision
1. Utilize `RecursiveCharacterTextSplitter` with separators `["\n\n", "\n", " ", ""]`.
2. Configure chunk size to 500 characters and overlap to 50 characters for high semantic density.
3. Perform chunking strictly within each page scope, ensuring each chunk maps to a single page.

## Consequences
- Every retrieved text chunk is strictly associated with exactly one source page number.
- High retrieval precision since semantic paragraphs remain unified within chunks.
- Avoids citation ambiguity where a chunk overlaps multiple arbitrary pages.
