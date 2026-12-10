"""ASGI integration tests for the combined Starlette server (/health, /bq, /geo)."""

from starlette.testclient import TestClient
from server import app


def test_health_endpoint_and_mounts():
    with TestClient(app) as client:
        resp = client.get("/health")
        assert resp.status_code == 200
        body = resp.json()
        assert body["status"] == "ok"
        assert body["endpoints"]["bigquery"] == "/bq/mcp"
        assert body["endpoints"]["weather_and_routing"] == "/geo/mcp"
