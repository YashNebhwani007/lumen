# REST API Reference & Integration Guide

Complete HTTP API specification for integrating external services with Lumen Document Intelligence.

## Endpoints

### 1. `GET /health`
Returns system health, model configurations, and operational status.

### 2. `POST /upload`
Uploads and indexes a PDF document.
- **Form Data**: `file` (multipart/form-data, PDF only)
- **Response**: `session_id`, `summary`, `page_count`, `chunk_count`

### 3. `POST /chat`
Submits a conversational query against an active session.
- **Payload**:
  ```json
  {
    "session_id": "uuid-v4",
    "query": "What is the net revenue for Q2?",
    "chat_history": []
  }
  ```
- **Response**: `answer` (string with citations), `sources` (list of citations)

### 4. `DELETE /session/{session_id}`
Deletes vector collection and stored files for the specified session.
