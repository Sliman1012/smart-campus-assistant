"""
test_ai.py
----------
Unit tests for ai.py (classify_intent and generate_answer).

All Claude API calls are mocked with unittest.mock so:
- Tests run instantly (no network calls).
- Tests cost nothing (no API usage).
- Tests are deterministic (no random AI responses).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import MagicMock, patch
from prompts import INTENT_CATEGORIES, FALLBACK_MESSAGE


# ── Helpers ──────────────────────────────────────────────────────────────────

def make_message_mock(text: str):
    """Create a mock that looks like an anthropic Messages response."""
    block = MagicMock()
    block.text = text
    msg = MagicMock()
    msg.content = [block]
    return msg


def make_stream_mock(text: str):
    """Create a mock that mimics the streaming context manager."""
    final = make_message_mock(text)
    stream = MagicMock()
    stream.__enter__ = MagicMock(return_value=stream)
    stream.__exit__ = MagicMock(return_value=False)
    stream.get_final_message.return_value = final
    return stream


# ── classify_intent ───────────────────────────────────────────────────────────

@patch("ai.client")
def test_classify_intent_returns_valid_category(mock_client):
    """When Claude returns a known category, it should be returned as-is."""
    mock_client.messages.create.return_value = make_message_mock("exam_info")
    from ai import classify_intent
    result = classify_intent("When is the exam?")
    assert result == "exam_info"


@patch("ai.client")
def test_classify_intent_all_valid_categories(mock_client):
    """Each known category string should be accepted without fallback."""
    from ai import classify_intent
    for category in INTENT_CATEGORIES:
        mock_client.messages.create.return_value = make_message_mock(category)
        assert classify_intent("some question") == category


@patch("ai.client")
def test_classify_intent_unknown_falls_back_to_general(mock_client):
    """If Claude returns an unexpected value, default to 'general_info'."""
    mock_client.messages.create.return_value = make_message_mock("something_random")
    from ai import classify_intent
    result = classify_intent("gibberish question")
    assert result == "general_info"


@patch("ai.client")
def test_classify_intent_strips_whitespace(mock_client):
    """Extra spaces/newlines in Claude's response should be handled."""
    mock_client.messages.create.return_value = make_message_mock("  lecturer_info\n")
    from ai import classify_intent
    result = classify_intent("Who is the lecturer?")
    assert result == "lecturer_info"


@patch("ai.client")
def test_classify_intent_case_insensitive(mock_client):
    """Category matching should be case-insensitive."""
    mock_client.messages.create.return_value = make_message_mock("EXAM_INFO")
    from ai import classify_intent
    result = classify_intent("When is the exam?")
    assert result == "exam_info"


# ── generate_answer ───────────────────────────────────────────────────────────

@patch("ai.client")
def test_generate_answer_returns_string(mock_client):
    """A normal response should return a non-empty string."""
    mock_client.messages.stream.return_value = make_stream_mock("The exam is on April 17.")
    from ai import generate_answer
    answer, is_fallback, elapsed = generate_answer("When is the exam?")
    assert isinstance(answer, str)
    assert len(answer) > 0


@patch("ai.client")
def test_generate_answer_no_fallback_for_normal_response(mock_client):
    """is_fallback must be False when Claude gives a regular answer."""
    mock_client.messages.stream.return_value = make_stream_mock("Office hours are Sunday 10-12.")
    from ai import generate_answer
    _, is_fallback, _ = generate_answer("What are office hours?")
    assert is_fallback is False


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


@patch("ai.client")
def test_generate_answer_fallback_returns_standard_message(mock_client):
    """The fallback answer must always be the defined FALLBACK_MESSAGE constant."""
    mock_client.messages.stream.return_value = make_stream_mock("FALLBACK: No idea.")
    from ai import generate_answer
    answer, _, __ = generate_answer("irrelevant question")
    assert answer == FALLBACK_MESSAGE


@patch("ai.client")
def test_generate_answer_does_not_expose_fallback_prefix(mock_client):
    """The raw 'FALLBACK:' prefix must never reach the final answer string."""
    mock_client.messages.stream.return_value = make_stream_mock("FALLBACK: something")
    from ai import generate_answer
    answer, _, __ = generate_answer("out of scope question")
    assert not answer.startswith("FALLBACK:")
