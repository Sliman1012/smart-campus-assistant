"""
test_routes.py
--------------
Integration tests for FastAPI endpoints using TestClient.
AI functions are mocked — validates routing and response structure only.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import patch
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_returns_200():
    """Health endpoint must return HTTP 200."""
    response = client.get("/health")
    assert response.status_code == 200


@patch("routes.classify_intent", return_value="exam_info")
@patch("routes.generate_answer", return_value=("The exam is on April 17.", False, 1.5))
def test_ask_returns_200(mock_gen, mock_cls):
    """Valid question must return HTTP 200 with all required fields."""
    response = client.post("/ask", json={"question": "When is the exam?"})
    assert response.status_code == 200
    data = response.json()
    assert "question" in data
    assert "intent" in data
    assert "answer" in data
    assert "is_fallback" in data
