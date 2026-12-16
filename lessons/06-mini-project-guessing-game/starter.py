"""Lesson 6: Mini project - the number guessing game.

This uses everything: variables, input, if/elif/else, loops and functions.
Run the tests with:  python -m pytest lessons/06-mini-project-guessing-game
Play your game with:  python starter.py
"""

import random  # noqa: F401  (you will use this in play)


def check_guess(secret, guess):
    """Return 'too low', 'too high' or 'correct' (comparing guess to secret)."""
    # TODO: if / elif / else
    pass


def parse_guess(text, low, high):
    """Turn what the player typed into a whole number, or return None if it isn't valid.

    Valid means: only digits (spaces around it are fine) AND between low and high inclusive.
    parse_guess(" 42 ", 1, 100) -> 42     parse_guess("abc", 1, 100) -> None
    parse_guess("500", 1, 100) -> None
    """
    # TODO: text.strip() removes spaces; text.isdigit() checks for digits only; int() converts
    pass


def rate_attempts(tries):
    """Return a message: 4 or fewer tries -> 'Amazing!', 5 to 7 -> 'Great job!', else 'You got there!'"""
    # TODO
    pass


def play(low=1, high=100, max_tries=7):
    """Play one round. Returns (won, tries): won is True/False, tries is how many valid guesses were used.

    Steps:
      1. secret = random.randint(low, high)
      2. Loop until the player wins or has used max_tries valid guesses.
      3. Ask with input(f"Guess a number from {low} to {high}: ")
      4. If parse_guess says None, print "Please type a whole number from <low> to <high>."
         (an invalid entry does NOT use up a try)
      5. Otherwise print check_guess's answer. If it is 'correct', print rate_attempts(tries) and win.
      6. If the player runs out of tries, print "Out of tries! The number was <secret>."
    """
    # TODO: write the game loop using the three functions above
    pass


if __name__ == "__main__":
    play()
