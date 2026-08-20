"""Warm-up exercises.

Every function below raises NotImplementedError. Replace each one with a real
implementation until `pytest test_exercises.py` passes.

Work top to bottom - they get harder. Run the tests after each function so you
get a green light regularly instead of debugging seven things at once.
"""


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit.

    >>> celsius_to_fahrenheit(0)
    32.0
    >>> celsius_to_fahrenheit(100)
    212.0
    """
    raise NotImplementedError


def count_vowels(text):
    """Count the vowels (a, e, i, o, u) in `text`, ignoring case.

    >>> count_vowels("Hello World")
    3
    """
    raise NotImplementedError


def fizzbuzz(n):
    """Return a list of the FizzBuzz results for 1 through `n` inclusive.

    Multiples of 3 become "Fizz", multiples of 5 become "Buzz", multiples of
    both become "FizzBuzz", everything else is the number as a string.

    >>> fizzbuzz(5)
    ['1', '2', 'Fizz', '4', 'Buzz']
    """
    raise NotImplementedError


def word_frequencies(text):
    """Count how often each word appears, ignoring case.

    Split on whitespace. Don't worry about punctuation.

    >>> word_frequencies("the cat The hat")
    {'the': 2, 'cat': 1, 'hat': 1}
    """
    raise NotImplementedError


def is_palindrome(text):
    """Return True if `text` reads the same forwards and backwards.

    Ignore case, spaces, and punctuation - compare only letters and digits.

    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    >>> is_palindrome("hello")
    False
    """
    raise NotImplementedError


def second_largest(numbers):
    """Return the second largest *distinct* value, or None if there isn't one.

    >>> second_largest([3, 1, 4, 1, 5])
    4
    >>> second_largest([7, 7, 7]) is None
    True
    """
    raise NotImplementedError


def flatten(nested):
    """Flatten an arbitrarily nested list into a single flat list.

    The nesting can go any number of levels deep, which is your hint that a
    loop alone won't cut it.

    >>> flatten([1, [2, [3, 4]], 5])
    [1, 2, 3, 4, 5]
    """
    raise NotImplementedError
