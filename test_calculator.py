"""Tests for calculator.py."""

from calculator import add, subtract


def test_add_returns_sum():
    """Check that add(a, b) returns the expected total."""
    # Arrange: choose two small numbers that are easy to verify by hand.
    first_number = 2
    second_number = 3

    # Act: call the function we want to test.
    result = add(first_number, second_number)

    # Assert: confirm the result is correct.
    assert result == 5


def test_subtract_returns_difference():
    """Check that subtract(a, b) returns the expected difference."""
    # Arrange: choose two small numbers that are easy to verify by hand.
    first_number = 7
    second_number = 4

    # Act: call the new function we want to test.
    result = subtract(first_number, second_number)

    # Assert: confirm the result is correct.
    assert result == 3
