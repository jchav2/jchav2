"""Tests for exercises.py.

Run them with:

    pytest test_exercises.py

They all fail until you implement the functions. That's expected - a failing
test is a to-do list that checks its own work.

Read a test before implementing its function. The test is the specification.
"""

import pytest

from exercises import (
    celsius_to_fahrenheit,
    count_vowels,
    fizzbuzz,
    flatten,
    is_palindrome,
    second_largest,
    word_frequencies,
)


class TestCelsiusToFahrenheit:
    def test_freezing(self):
        assert celsius_to_fahrenheit(0) == 32.0

    def test_boiling(self):
        assert celsius_to_fahrenheit(100) == 212.0

    def test_the_point_where_the_scales_meet(self):
        assert celsius_to_fahrenheit(-40) == -40.0

    def test_handles_fractions(self):
        assert celsius_to_fahrenheit(37) == pytest.approx(98.6)


class TestCountVowels:
    def test_mixed_case(self):
        assert count_vowels("Hello World") == 3

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_uppercase_counts_too(self):
        assert count_vowels("AEIOU") == 5

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_empty_string(self):
        assert count_vowels("") == 0


class TestFizzBuzz:
    def test_first_five(self):
        assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]

    def test_hits_fizzbuzz_at_fifteen(self):
        assert fizzbuzz(15)[-1] == "FizzBuzz"

    def test_length_matches_input(self):
        assert len(fizzbuzz(100)) == 100

    def test_everything_is_a_string(self):
        assert all(isinstance(item, str) for item in fizzbuzz(20))


class TestWordFrequencies:
    def test_counts_repeats_ignoring_case(self):
        assert word_frequencies("the cat The hat") == {"the": 2, "cat": 1, "hat": 1}

    def test_single_word(self):
        assert word_frequencies("hello") == {"hello": 1}

    def test_empty_string(self):
        assert word_frequencies("") == {}


class TestIsPalindrome:
    def test_simple(self):
        assert is_palindrome("racecar") is True

    def test_ignores_punctuation_and_case(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_not_a_palindrome(self):
        assert is_palindrome("hello") is False

    def test_digits_count(self):
        assert is_palindrome("12321") is True

    def test_empty_string_is_trivially_a_palindrome(self):
        assert is_palindrome("") is True


class TestSecondLargest:
    def test_with_duplicates(self):
        assert second_largest([3, 1, 4, 1, 5]) == 4

    def test_all_identical_has_no_second(self):
        assert second_largest([7, 7, 7]) is None

    def test_single_item_has_no_second(self):
        assert second_largest([1]) is None

    def test_empty_list_has_no_second(self):
        assert second_largest([]) is None

    def test_negatives(self):
        assert second_largest([-5, -2, -9]) == -5


class TestFlatten:
    def test_nested(self):
        assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]

    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_deeply_nested(self):
        assert flatten([[[[1]]], 2]) == [1, 2]

    def test_empty_inner_lists_disappear(self):
        assert flatten([1, [], [2, []], 3]) == [1, 2, 3]
