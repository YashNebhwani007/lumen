# Production Docker Deployment Guide

Lumen is engineered for zero-dependency containerized deployment using Docker and Docker Compose.

## Multi-Stage Build Architecture

- **Backend**: Python 3.11-slim base image, non-root user `appuser`, pre-warmed HuggingFace cache.
- **Frontend**: Node 20 alpine build stage compiling static assets into Nginx Alpine runtime.

## Quick Start via Docker Compose

```bash
# Set your Groq API key
export GROQ_API_KEY="gsk_..."

# Build and start services
docker compose up --build -d
```

## Container Health Checks

Backend exposes `/health` which Docker queries every 30 seconds:
```yaml
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
  interval: 30s
  timeout: 5s
  retries: 3
```
