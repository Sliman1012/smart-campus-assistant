"""
test_ai.py
----------
Unit tests for ai.py (classify_intent and generate_answer).
All Claude API calls are mocked — no network, no cost.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import MagicMock, patch
from prompts import FALLBACK_MESSAGE


def make_message_mock(text: str):
    block = MagicMock()
    block.text = text
    msg = MagicMock()
    msg.content = [block]
    return msg


def make_stream_mock(text: str):
    final = make_message_mock(text)
    stream = MagicMock()
    stream.__enter__ = MagicMock(return_value=stream)
    stream.__exit__ = MagicMock(return_value=False)
    stream.get_final_message.return_value = final
    return stream


@patch("ai.client")
def test_classify_intent_returns_valid_category(mock_client):
    """When Claude returns a known category, it should be returned as-is."""
    mock_client.messages.create.return_value = make_message_mock("exam_info")
    from ai import classify_intent
    result = classify_intent("When is the exam?")
    assert result == "exam_info"


@patch("ai.client")
def test_generate_answer_returns_string(mock_client):
    """A normal response should return a non-empty string."""
    mock_client.messages.stream.return_value = make_stream_mock("The exam is on April 17.")
    from ai import generate_answer
    answer, is_fallback, elapsed = generate_answer("When is the exam?")
    assert isinstance(answer, str)
    assert len(answer) > 0


@patch("ai.client")
def test_generate_answer_triggers_fallback_on_prefix(mock_client):
    """is_fallback must be True when Claude starts with 'FALLBACK:'."""
    mock_client.messages.stream.return_value = make_stream_mock(
        "FALLBACK: I don't have information about WiFi."
    )
    from ai import generate_answer
    answer, is_fallback, _ = generate_answer("What is the WiFi password?")
    assert is_fallback is True
    assert answer == FALLBACK_MESSAGE
