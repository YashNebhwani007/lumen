# RAG Chunking Strategies Guide

Effective text chunking is critical to RAG retrieval precision. Chunks that are too small lose
context; chunks that are too large dilute vector embeddings with extraneous semantics.

## LangChain RecursiveCharacterTextSplitter

Lumen uses recursive character splitting with a hierarchy of natural linguistic boundaries:
1. Double newlines (`\n\n` — paragraph boundaries)
2. Single newlines (`\n` — sentence or line breaks)
3. Spaces (` ` — word boundaries)
4. Character fallback (`""`)

## Parameter Selection Rationale

- **Chunk Size (500 characters)**: Captures approximately 75-100 words, representing a single
  coherent fact, definition, or argumentative claim.
- **Chunk Overlap (50 characters)**: Preserves boundary context across splits, ensuring phrases
  bridging two chunks are never cut off from their syntactic complements.

## Page Boundary Constraint

Lumen strictly prohibits chunks from crossing page boundaries. Every chunk is guaranteed to have
an unambiguous 1-indexed `page_number` for citation verification.
