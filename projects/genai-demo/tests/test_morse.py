"""Laptop-side tests for morse.py. Run from projects/genai-demo with: python -m pytest tests"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "micropython"))

import morse  # noqa: E402


def test_paris_is_50_units():
    # The standard PARIS word, including its trailing word gap, is 50 units.
    assert morse.total_units("PARIS ") == 50


def test_single_dit():
    assert morse.to_elements("E") == [(True, 1)]


def test_character_gap_is_three_units():
    assert morse.to_elements("EE") == [(True, 1), (False, 3), (True, 1)]


def test_word_gap_is_seven_units():
    assert morse.to_elements("E E") == [(True, 1), (False, 7), (True, 1)]


def test_unit_ms_at_20_wpm():
    assert morse.unit_ms(20) == 60


def test_lowercase_and_unknown_characters():
    assert morse.to_elements("e~") == [(True, 1)]
