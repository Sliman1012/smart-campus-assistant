"""
test_prompts.py
---------------
Unit tests for prompts.py — pure tests, no API calls.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from prompts import INTENT_CATEGORIES, FALLBACK_PREFIX


def test_intent_categories_expected_values():
    """Verify the six use-case categories from the SRS are present."""
    expected = {"lecturer_info", "exam_info", "general_info", "office_location", "course_staff", "technical_issue"}
    assert expected == set(INTENT_CATEGORIES)


def test_fallback_prefix_value():
    """FALLBACK_PREFIX must be exactly 'FALLBACK:' as Claude is instructed."""
    assert FALLBACK_PREFIX == "FALLBACK:"
