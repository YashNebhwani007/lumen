# ADR-18: Ephemeral Session Expiry and Automatic Vector Eviction TTL

## Status
Accepted

## Context
Accumulating ChromaDB vector collections and uploaded PDFs indefinitely would eventually exhaust
storage disk space on long-running server instances.

## Decision
1. Introduce 24-hour time-to-live (TTL) policy for inactive session folders and ChromaDB collections.
2. Implement automated cleanup script `scripts/clean_cache.py` runnable via cron or scheduler.
3. Support manual session eviction via `DELETE /session/{session_id}`.

## Consequences
- Bounded disk space consumption regardless of deployment uptime.
- Enhanced user privacy: historical documents and chat vectors are systematically purged.
- Predictable ChromaDB index performance without index fragmentation.
