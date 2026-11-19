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
