import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_example_case():
    """Test the primary example case."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_all_positive_and_equal():
    """Test a simple case with all positive numbers being the same."""
    assert longest_positive_streak([1, 1, 1]) == 3

def test_multiple_streaks_longest_first():
    """Test that the longest of multiple streaks is returned when it appears first."""
    assert longest_positive_streak([5, 6, 7, 0, 2, 3, -1, 4]) == 3

def test_with_zeros():
    """Test that zeros correctly break a streak."""
    assert longest_positive_streak([1, 2, 0, 3, 4, 5]) == 3

def test_with_negatives():
    """Test that negative numbers correctly break a streak."""
    assert longest_positive_streak([1, 2, -5, 3, 4]) == 2

def test_all_non_positive():
    """Test that a list with no positive numbers returns 0."""
    assert longest_positive_streak([-1, -2, 0, -5]) == 0

def test_streak_at_end():
    """Test when the longest streak is at the end of the list."""
    assert longest_positive_streak([-1, 0, 1, 2, 3, 4]) == 4