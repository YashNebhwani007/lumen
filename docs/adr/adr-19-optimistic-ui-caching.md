# ADR-19: Client-Side State Caching and Optimistic UI Updates

## Status
Accepted

## Context
When interacting with conversational documents, users expect immediate visual acknowledgment
when submitting questions and browsing generated summaries.

## Decision
1. Use React local state and optimistic UI rendering for user query bubbles.
2. Cache uploaded document summaries in `localStorage` keyed by `session_id`.
3. Provide animated typing indicators while awaiting Groq API response stream.

## Consequences
- Fluid, modern conversational user experience with zero perceived input lag.
- Page refreshes restore active document summary without re-requesting backend processing.
- Clean separation between ephemeral UI view state and backend persistent vectors.
