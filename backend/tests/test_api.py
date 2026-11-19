"""
Integration tests for FastAPI REST endpoints.
"""

from fastapi.testclient import TestClient


def test_root_index(client: TestClient) -> None:
    """Verify root index status and service title."""
    resp = client.get("/")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "online"
    assert "Lumen" in data["service"]


def test_health_endpoint(client: TestClient) -> None:
    """Verify health check returns valid JSON status and version."""
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "healthy"
    assert "groq_model" in data
    assert "embedding_model" in data


def test_session_not_found(client: TestClient) -> None:
    """Verify requesting non-existent session returns 404."""
    resp = client.get("/session/non_existent_uuid_12345")
    assert resp.status_code == 404
    assert "detail" in resp.json()


def test_upload_rejects_non_pdf(client: TestClient) -> None:
    """Verify upload endpoint rejects files with non-pdf extension."""
    files = {"file": ("malicious.txt", b"plain text data", "text/plain")}
    resp = client.post("/upload", files=files)
    assert resp.status_code == 400
    assert "Only PDF files are accepted" in resp.json()["detail"]


def test_chat_empty_session_returns_404(client: TestClient) -> None:
    """Verify chat query against unknown session returns 404."""
    payload = {
        "session_id": "missing_session_abc",
        "query": "What is the document about?",
        "chat_history": [],
    }
    resp = client.post("/chat", json=payload)
    assert resp.status_code == 404
    assert "not found" in resp.json()["detail"].lower()


def test_delete_nonexistent_session(client: TestClient) -> None:
    """Verify deleting a nonexistent session returns false/clean response."""
    resp = client.delete("/session/non_existent_session_id")
    assert resp.status_code == 200
    data = resp.json()
    assert data["session_id"] == "non_existent_session_id"


def test_cors_headers_allowed_origin(client: TestClient) -> None:
    """Verify CORS middleware adds Access-Control-Allow-Origin header."""
    headers = {
        "Origin": "http://localhost:5173",
        "Access-Control-Request-Method": "GET",
    }
    resp = client.options("/health", headers=headers)
    assert resp.headers.get("access-control-allow-origin") == "http://localhost:5173"


def test_chat_query_exceeds_max_length(client: TestClient) -> None:
    """Verify chat query exceeding 2000 chars is rejected with 422."""
    payload = {
        "session_id": "test_session",
        "query": "A" * 2005,
        "chat_history": [],
    }
    resp = client.post("/chat", json=payload)
    assert resp.status_code == 422
