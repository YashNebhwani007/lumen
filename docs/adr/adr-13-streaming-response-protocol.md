# ADR-13: Streaming Response Protocol Evaluating SSE vs WebSockets

## Status
Accepted

## Context
While Groq inference generates tokens extremely fast, real-time token streaming improves perceived
interactivity and time-to-first-token (TTFT) for long analytical responses.

## Decision
1. Design API architecture to support Server-Sent Events (SSE) via Starlette `StreamingResponse`.
2. Prefer SSE over full WebSockets due to HTTP/2 multiplexing, native browser reconnection, and simplicity.
3. Deliver citation sources either as leading metadata headers or trailing SSE event payloads.

## Consequences
- Immediate UI rendering feedback as tokens stream from Groq LPUs.
- Lower complexity than duplex WebSockets: works seamlessly through standard HTTP reverse proxies.
- Clean fallback to standard JSON response payloads for headless CLI and automated testing.
