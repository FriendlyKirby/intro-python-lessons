"""Lesson 2: Input and conditionals (if / elif / else).

Run the tests with:  python -m pytest lessons/02-input-and-conditionals
"""


def sign_of(n):
    """Return the text 'positive', 'negative' or 'zero'."""
    # TODO: use if / elif / else
    pass


def grade_letter(score):
    """Return 'A' for 90+, 'B' for 80-89, 'C' for 70-79, 'D' for 60-69, else 'F'."""
    # TODO: check the biggest score first, then work down with elif
    pass


def can_ride(height_cm, age):
    """A ride needs height of at least 120 cm AND age of at least 8. Return True or False."""
    # TODO: combine two comparisons with 'and'
    pass


def fizz_word(n):
    """Return 'FizzBuzz' if n divides by 3 and 5, 'Fizz' if by 3, 'Buzz' if by 5, else str(n)."""
    # TODO: hint: n % 3 == 0 asks "does 3 divide n evenly?". Which check should go first?
    pass


def greeter():
    """Ask 'What is your name? ' then 'How are you (good/bad)? ' using input().

    - If the answer is 'good' (any capitals), print: Great to hear, <name>!
    - If the answer is 'bad', print: Sorry to hear that, <name>.
    - Otherwise print: Thanks for sharing, <name>.
    """
    # TODO: name = input("What is your name? ")
    # TODO: ask the mood, and use .lower() so 'GOOD' works too
    pass


if __name__ == "__main__":
    greeter()
