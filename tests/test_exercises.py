"""Self-check tests for Week 1: Python fundamentals."""

import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from exercises import (
    c_to_f,
    count_vowels,
    f_to_c,
    initials,
    receipt_total,
    reverse_word,
)


# --- Temperature converter -------------------------------------------------

def test_c_to_f_freezing():
    assert c_to_f(0) == pytest.approx(32.0)


def test_c_to_f_boiling():
    assert c_to_f(100) == pytest.approx(212.0)


def test_c_to_f_minus_40_is_the_same_in_both():
    assert c_to_f(-40) == pytest.approx(-40.0)


def test_c_to_f_body_temperature():
    assert c_to_f(37) == pytest.approx(98.6)


def test_f_to_c_freezing():
    assert f_to_c(32) == pytest.approx(0.0)


def test_f_to_c_boiling():
    assert f_to_c(212) == pytest.approx(100.0)


def test_f_to_c_round_trip():
    assert f_to_c(c_to_f(25)) == pytest.approx(25.0)


# --- Receipt calculator ----------------------------------------------------

def test_receipt_total_simple():
    assert receipt_total(100, 0.08, 0.15) == pytest.approx(123.00)


def test_receipt_total_no_tax_no_tip():
    assert receipt_total(50, 0, 0) == pytest.approx(50.00)


def test_receipt_total_zero_subtotal():
    assert receipt_total(0, 0.08, 0.15) == pytest.approx(0.00)


def test_receipt_total_rounds_to_two_decimals():
    # 23.45 * 1.27 = 29.7815 -> 29.78
    assert receipt_total(23.45, 0.07, 0.20) == pytest.approx(29.78)


def test_receipt_total_tax_only():
    assert receipt_total(80, 0.10, 0) == pytest.approx(88.00)


# --- String drills ----------------------------------------------------------

def test_initials_two_names():
    assert initials("Rene Kouakou") == "R.K."


def test_initials_three_names():
    assert initials("Grace Marie Kouakou") == "G.M.K."


def test_initials_single_name():
    assert initials("Rene") == "R."


def test_initials_lowercase_input():
    assert initials("rene kouakou") == "R.K."


def test_initials_extra_spaces():
    assert initials("  Rene   Kouakou  ") == "R.K."


def test_initials_empty():
    assert initials("") == ""


def test_reverse_word():
    assert reverse_word("python") == "nohtyp"


def test_reverse_word_single_letter():
    assert reverse_word("a") == "a"


def test_reverse_word_empty():
    assert reverse_word("") == ""


def test_reverse_word_palindrome():
    assert reverse_word("level") == "level"


def test_count_vowels_basic():
    assert count_vowels("Hello") == 2


def test_count_vowels_all_vowels_uppercase():
    assert count_vowels("AEIOU") == 5


def test_count_vowels_none():
    assert count_vowels("rhythm") == 0


def test_count_vowels_empty():
    assert count_vowels("") == 0


def test_count_vowels_sentence():
    assert count_vowels("Python is fun") == 3
