"""Health check tests"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_ping():
    """Test ping endpoint"""
    response = client.get("/api/v1/health/ping")
    assert response.status_code == 200
    assert response.json()["status"] == "alive"


def test_status():
    """Test status endpoint"""
    response = client.get("/api/v1/health/status")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
