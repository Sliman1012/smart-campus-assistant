"""
test_prompts.py
---------------
Unit tests for prompts.py.
These tests are pure — no API calls, no mocking needed.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from prompts import (
    INTENT_CATEGORIES,
    SYSTEM_PROMPT,
    FALLBACK_MESSAGE,
    FALLBACK_PREFIX,
    classify_prompt,
)


def test_intent_categories_not_empty():
    """There must be at least one intent category defined."""
    assert len(INTENT_CATEGORIES) > 0


def test_intent_categories_expected_values():
    """Verify the six use-case categories from the SRS are present."""
    expected = {"lecturer_info", "exam_info", "general_info", "office_location", "course_staff", "technical_issue"}
    assert expected == set(INTENT_CATEGORIES)


def test_system_prompt_contains_campus_sections():
    """System prompt must include all three data sections (as JSON keys)."""
    assert "lecturers" in SYSTEM_PROMPT
    assert "exams" in SYSTEM_PROMPT
    assert "faqs" in SYSTEM_PROMPT


def test_system_prompt_contains_fallback_instruction():
    """System prompt must instruct Claude to use the FALLBACK: prefix."""
    assert FALLBACK_PREFIX in SYSTEM_PROMPT


def test_system_prompt_contains_english_instruction():
    """System prompt must instruct Claude to be concise and helpful."""
    assert "concise" in SYSTEM_PROMPT


def test_classify_prompt_includes_question():
    """The built prompt must contain the user's question."""
    q = "When is the Algorithms exam?"
    result = classify_prompt(q)
    assert q in result


def test_classify_prompt_includes_all_categories():
    """Every intent category must appear in the classification prompt."""
    result = classify_prompt("test question")
    for category in INTENT_CATEGORIES:
        assert category in result


def test_fallback_prefix_value():
    """FALLBACK_PREFIX must be exactly 'FALLBACK:' as Claude is instructed."""
    assert FALLBACK_PREFIX == "FALLBACK:"


def test_fallback_message_not_empty():
    """Fallback message must be a non-empty string."""
    assert isinstance(FALLBACK_MESSAGE, str)
    assert len(FALLBACK_MESSAGE) > 0
