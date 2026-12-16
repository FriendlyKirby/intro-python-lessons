"""Lesson 3: Loops (for and while).

Run the tests with:  python -m pytest lessons/03-loops
"""


def count_up(n):
    """Return a list of the whole numbers from 1 up to and including n. count_up(3) -> [1, 2, 3]"""
    # TODO: start with an empty list, loop with range(1, n + 1), and append each number
    pass


def sum_to(n):
    """Return 1 + 2 + 3 + ... + n. sum_to(4) -> 10. For n = 0 the answer is 0."""
    # TODO: make a variable total = 0 BEFORE the loop, then add to it inside the loop
    pass


def times_table(n):
    """Return a list of 10 strings like '3 x 1 = 3', '3 x 2 = 6', ... '3 x 10 = 30' (for n = 3)."""
    # TODO: loop i from 1 to 10 and build each line with an f-string
    pass


def count_vowels(text):
    """Return how many letters in text are a, e, i, o or u (capital letters count too)."""
    # TODO: a for loop can go through the letters of a string: for letter in text:
    pass


def stars_triangle(n):
    """Return a list of n strings: '*', '**', '***', ... For n = 3 -> ['*', '**', '***']"""
    # TODO: in row number i, you need i stars. "*" * 3 gives "***"
    pass


def countdown(n):
    """Print n, n-1, ... 1 each on its own line, then print 'Liftoff!'"""
    # TODO: use a while loop. Don't forget to change n inside the loop or it never stops!
    pass


def doublings_until(start, target):
    """Count how many times start must be doubled until it is at least target.

    doublings_until(1, 10) -> 4   (1 -> 2 -> 4 -> 8 -> 16)
    Assume start is bigger than 0.
    """
    # TODO: a while loop is perfect when you don't know how many times to repeat
    pass


if __name__ == "__main__":
    countdown(3)
    print(count_up(5))
