"""Error detection tests"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_detect_logic_error():
    """Test logic error detection"""
    payload = {
        "title": "Check Even Number",
        "description": "Function to check if a number is even",
        "code": "def is_even(n):\n    return n % 2 == 1",
        "language": "python"
    }
    response = client.post("/api/v1/errors/detect", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_get_error_types():
    """Test getting error types"""
    response = client.get("/api/v1/errors/types")
    assert response.status_code == 200
    assert "error_types" in response.json()


def test_get_supported_languages():
    """Test getting supported languages"""
    response = client.get("/api/v1/errors/languages")
    assert response.status_code == 200
    assert "languages" in response.json()
