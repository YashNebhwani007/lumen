# ADR-14: Maximum File Size Bounds and Memory Leak Mitigation

## Status
Accepted

## Context
Unrestricted PDF file uploads could exhaust server memory or disk storage if extremely large
files (hundreds of megabytes) are submitted concurrently.

## Decision
1. Enforce strict 50MB file size limit per upload request (`settings.MAX_FILE_SIZE_MB = 50`).
2. Stream uploads to disk in chunks using `aiofiles` instead of buffering complete files in RAM.
3. Automatically close PyMuPDF document handles in `finally` blocks to release C-heap buffers.

## Consequences
- Protects container memory from out-of-memory (OOM) crashes under high upload concurrency.
- Ensures fast ingestion turnaround and predictable CPU/RAM resource bounds.
- Provides immediate HTTP 413 / 400 rejection for oversized files with informative error messages.
