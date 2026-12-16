"""Lesson 5: Lists.

Run the tests with:  python -m pytest lessons/05-lists
"""


def average(numbers):
    """Return the average (mean) of a list of numbers. An empty list gives 0."""
    # TODO: add everything up in a loop, then divide by len(numbers)
    pass


def largest(numbers):
    """Return the biggest number in the list, or None for an empty list. Try without max()."""
    # TODO: remember the biggest-so-far in a variable and update it as you loop
    pass


def count_over(numbers, limit):
    """Return how many numbers are strictly greater than limit."""
    # TODO
    pass


def remove_negatives(numbers):
    """Return a NEW list with only the numbers that are 0 or more. Don't change the original."""
    # TODO: start with result = [] and append the good ones
    pass


def reverse_list(items):
    """Return a NEW list with the items in reverse order. Don't change the original."""
    # TODO: hint: you can loop backwards, or look up slicing items[::-1]
    pass


def numbered(items):
    """Return a list of strings like ['1. milk', '2. eggs'] from ['milk', 'eggs']."""
    # TODO: hint: enumerate(items, start=1) gives you the number AND the item
    pass


if __name__ == "__main__":
    scores = [7, 3, 9]
    print(average(scores), largest(scores))
