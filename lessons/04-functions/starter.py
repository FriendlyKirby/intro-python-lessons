"""Lesson 4: Functions (def, parameters, return, default values).

Run the tests with:  python -m pytest lessons/04-functions
"""


def celsius_to_fahrenheit(celsius):
    """Return the temperature in Fahrenheit: celsius * 9 / 5 + 32."""
    # TODO: return the answer. Printing it is not the same as returning it!
    pass


def is_even(n):
    """Return True if n is even, otherwise False."""
    # TODO: even numbers have no remainder when divided by 2 (use %)
    pass


def biggest_of_three(a, b, c):
    """Return the biggest of three numbers. (Try without the built-in max!)"""
    # TODO: compare with if / elif / else
    pass


def make_title(name, title="Captain"):
    """Return the title and name joined by a space. make_title('Kirby') -> 'Captain Kirby'.

    If a different title is given, use it: make_title('Ada', 'Dr.') -> 'Dr. Ada'
    """
    # TODO: the default value is already set in the def line above
    pass


def repeat_word(word, times=2, separator=" "):
    """Return word repeated `times` times, joined by separator.

    repeat_word("hi") -> "hi hi"
    repeat_word("na", 4, "-") -> "na-na-na-na"
    """
    # TODO: build a list or a string in a loop (or look up str.join)
    pass


def describe_number(n):
    """Return e.g. '7 is odd' or '10 is even'. Reuse your is_even function!"""
    # TODO: call is_even(n) inside this function
    pass


if __name__ == "__main__":
    print(celsius_to_fahrenheit(100))
    print(make_title("Kirby"))
