"""
test_routes.py
--------------
Integration tests for the FastAPI endpoints using TestClient.
The AI functions (classify_intent, generate_answer) are mocked so
these tests validate routing, validation, and response structure only.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import patch
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# ── /health ───────────────────────────────────────────────────────────────────

def test_health_returns_200():
    """Health endpoint must return HTTP 200."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_ok_status():
    """Health endpoint must return {'status': 'ok'}."""
    response = client.get("/health")
    assert response.json() == {"status": "ok"}


# ── /ask — input validation ───────────────────────────────────────────────────

def test_ask_empty_question_returns_400():
    """Empty question string must be rejected with 400."""
    response = client.post("/ask", json={"question": ""})
    assert response.status_code == 400


def test_ask_missing_question_field_returns_422():
    """Missing 'question' field must be rejected by Pydantic with 422."""
    response = client.post("/ask", json={})
    assert response.status_code == 422


def test_ask_wrong_type_returns_422():
    """Non-string question must be rejected with 422."""
    response = client.post("/ask", json={"question": 123})
    assert response.status_code == 422


# ── /ask — successful responses ───────────────────────────────────────────────

@patch("routes.classify_intent", return_value="exam_info")
@patch("routes.generate_answer", return_value=("The exam is on April 17.", False, 1.5))
def test_ask_returns_200(mock_gen, mock_cls):
    """Valid question must return HTTP 200."""
    response = client.post("/ask", json={"question": "When is the exam?"})
    assert response.status_code == 200


@patch("routes.classify_intent", return_value="exam_info")
@patch("routes.generate_answer", return_value=("The exam is on April 17.", False, 1.5))
def test_ask_response_has_required_fields(mock_gen, mock_cls):
    """Response must include question, intent, answer, and is_fallback."""
    response = client.post("/ask", json={"question": "When is the exam?"})
    data = response.json()
    assert "question" in data
    assert "intent" in data
    assert "answer" in data
    assert "is_fallback" in data


@patch("routes.classify_intent", return_value="exam_info")
@patch("routes.generate_answer", return_value=("The exam is on April 17.", False, 1.5))
def test_ask_echoes_question(mock_gen, mock_cls):
    """The question field in the response must match the original input."""
    q = "When is the exam?"
    response = client.post("/ask", json={"question": q})
    assert response.json()["question"] == q


@patch("routes.classify_intent", return_value="lecturer_info")
@patch("routes.generate_answer", return_value=("Office hours are Sunday 10-12.", False, 1.5))
def test_ask_intent_is_passed_through(mock_gen, mock_cls):
    """The intent returned by classify_intent must appear in the response."""
    response = client.post("/ask", json={"question": "What are office hours?"})
    assert response.json()["intent"] == "lecturer_info"


@patch("routes.classify_intent", return_value="general_info")
@patch("routes.generate_answer", return_value=("I'm not sure.", True, 1.5))
def test_ask_fallback_flag_is_true(mock_gen, mock_cls):
    """When generate_answer signals fallback, is_fallback must be True."""
    response = client.post("/ask", json={"question": "What is the WiFi password?"})
    assert response.json()["is_fallback"] is True


@patch("routes.classify_intent", return_value="exam_info")
@patch("routes.generate_answer", return_value=("The exam is on April 17.", False, 1.5))
def test_ask_fallback_flag_is_false_for_normal(mock_gen, mock_cls):
    """For a normal answer, is_fallback must be False."""
    response = client.post("/ask", json={"question": "When is the exam?"})
    assert response.json()["is_fallback"] is False


@patch("routes.classify_intent", return_value="exam_info")
@patch("routes.generate_answer", return_value=("The exam is on April 17.", False, 1.5))
def test_ask_whitespace_question_is_trimmed(mock_gen, mock_cls):
    """Leading/trailing whitespace must be stripped from the question."""
    response = client.post("/ask", json={"question": "  When is the exam?  "})
    assert response.json()["question"] == "When is the exam?"
