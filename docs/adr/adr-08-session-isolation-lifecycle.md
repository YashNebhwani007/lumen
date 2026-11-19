# ADR-08: Session-Based Collection Isolation and Cleanup Lifecycle

## Status
Accepted

## Context
Multiple concurrent users upload different proprietary documents. Documents and vector embeddings
must remain isolated and be easily purgeable upon session termination.

## Decision
1. Assign every upload session a unique UUID v4 `session_id`.
2. Create dedicated ChromaDB collection `session_{session_id}` per user session.
3. Provide a `DELETE /session/{session_id}` endpoint that purges both vector collections and files.

## Consequences
- Zero cross-tenant document data leakage across concurrent user interactions.
- Immediate resource reclamation when users navigate away or clear their session.
- Simpler GDPR and data retention compliance.
