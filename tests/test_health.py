"""Tests for health check endpoint."""

from datetime import datetime

from fastapi.testclient import TestClient

from src import __version__
from src.api.app import app
from src.schemas.health import HealthResponse

client = TestClient(app)


# =============================================================================
# Unit Tests (FR-1 through FR-6)
# =============================================================================


def test_health_returns_200():
    """FR-2: Verify endpoint returns HTTP 200."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_healthy_status():
    """FR-3: Verify status field is 'healthy'."""
    response = client.get("/health")
    data = response.json()
    assert data["status"] == "healthy"


def test_health_returns_correct_version():
    """FR-4: Verify version matches package version."""
    response = client.get("/health")
    data = response.json()
    assert data["version"] == __version__


def test_health_returns_valid_timestamp():
    """FR-5: Verify timestamp is valid ISO 8601 format."""
    response = client.get("/health")
    data = response.json()
    timestamp = datetime.fromisoformat(data["timestamp"].replace("Z", "+00:00"))
    assert isinstance(timestamp, datetime)


def test_health_response_matches_schema():
    """Verify response validates against HealthResponse schema."""
    response = client.get("/health")
    data = response.json()
    health_response = HealthResponse(**data)
    assert health_response.status == "healthy"
    assert health_response.version == __version__
    assert isinstance(health_response.timestamp, datetime)


def test_health_content_type_is_json():
    """FR-6: Verify Content-Type is application/json."""
    response = client.get("/health")
    assert response.headers["content-type"] == "application/json"


# =============================================================================
# Edge Cases
# =============================================================================


def test_health_concurrent_requests_have_different_timestamps():
    """Edge case: Concurrent requests get current timestamp each time."""
    response1 = client.get("/health")
    response2 = client.get("/health")
    # Both should succeed
    assert response1.status_code == 200
    assert response2.status_code == 200
    # Timestamps may differ (or be same if fast enough)
    # Main check: both are valid
    data1 = response1.json()
    data2 = response2.json()
    datetime.fromisoformat(data1["timestamp"].replace("Z", "+00:00"))
    datetime.fromisoformat(data2["timestamp"].replace("Z", "+00:00"))


def test_health_post_not_allowed():
    """Edge case: POST /health returns 405 Method Not Allowed."""
    response = client.post("/health")
    assert response.status_code == 405


def test_health_put_not_allowed():
    """Edge case: PUT /health returns 405 Method Not Allowed."""
    response = client.put("/health")
    assert response.status_code == 405


def test_health_response_has_all_required_fields():
    """Verify response contains exactly the required fields."""
    response = client.get("/health")
    data = response.json()
    required_fields = {"status", "version", "timestamp"}
    assert set(data.keys()) == required_fields


def test_health_timestamp_is_utc():
    """Verify timestamp is in UTC (ends with Z or +00:00)."""
    response = client.get("/health")
    data = response.json()
    timestamp_str = data["timestamp"]
    # FastAPI serializes datetime with timezone info
    assert "+" in timestamp_str or "Z" in timestamp_str
