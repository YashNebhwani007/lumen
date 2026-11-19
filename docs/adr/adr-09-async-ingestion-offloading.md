# ADR-09: FastAPI Async Background Task Offloading for Heavy Ingestion

## Status
Accepted

## Context
Large PDF documents (50+ pages) require seconds to parse, chunk, and embed. Blocking the main
event loop degrades overall API throughput and responsiveness for concurrent chat requests.

## Decision
1. Leverage FastAPI async endpoints and `aiofiles` for non-blocking file upload streaming.
2. Offload heavy embedding operations using asynchronous execution pools where appropriate.
3. Keep HTTP connections responsive with progress reporting capabilities.

## Consequences
- FastAPI event loop remains responsive to concurrent chat queries during heavy PDF uploads.
- Smooth upload user experience without request timeouts on large files.
