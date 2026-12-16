"""Lesson 1: Printing and variables.

Fill in each TODO, then run:  python -m pytest lessons/01-printing-and-variables
"""


def print_banner(text):
    """Print a box around text. For "Hi" it prints these three lines:

    ******
    * Hi *
    ******
    """
    # TODO: the top and bottom lines are "*" repeated (len(text) + 4) times.
    # TODO: the middle line is "* " + text + " *".
    pass


def make_greeting(name):
    """Return the text 'Hello, <name>! Welcome to Python.' (return it, don't print it)."""
    # TODO: use an f-string, like f"Hi {name}"
    pass


def pet_summary(name, age, animal):
    """Return e.g. 'Rex is a 3-year-old dog.'"""
    # TODO: build the sentence with an f-string. age is a number!
    pass


def dog_years(age):
    """Return the age in 'dog years' (multiply by 7)."""
    # TODO
    pass


def rectangle_area(width, height):
    """Return width times height."""
    # TODO
    pass


def snack_total(price, count):
    """Return the total cost as text like '$3.50' (always 2 decimal places)."""
    # TODO: multiply first, then format the number: f"{x:.2f}"
    pass


if __name__ == "__main__":
    # Try your functions here! Run this file with:  python starter.py
    print_banner("Hello Python")
    print(make_greeting("Sam"))
