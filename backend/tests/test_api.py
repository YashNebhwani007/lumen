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
    assert "Only PDF files are supported" in resp.json()["detail"]
