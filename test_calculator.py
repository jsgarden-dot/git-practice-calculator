"""Tests for calculator.py."""

from calculator import add


def test_add_returns_sum():
    """Check that add(a, b) returns the expected total."""
    # Arrange: choose two small numbers that are easy to verify by hand.
    first_number = 2
    second_number = 3

    # Act: call the function we want to test.
    result = add(first_number, second_number)

    # Assert: confirm the result is correct.
    assert result == 5
