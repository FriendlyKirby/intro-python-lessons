"""Lesson 6: Mini project - the number guessing game (solution)."""

import random


def check_guess(secret, guess):
    if guess < secret:
        return "too low"
    elif guess > secret:
        return "too high"
    else:
        return "correct"


def parse_guess(text, low, high):
    text = text.strip()
    if not text.isdigit():
        return None
    number = int(text)
    if number < low or number > high:
        return None
    return number


def rate_attempts(tries):
    if tries <= 4:
        return "Amazing!"
    elif tries <= 7:
        return "Great job!"
    else:
        return "You got there!"


def play(low=1, high=100, max_tries=7):
    secret = random.randint(low, high)
    tries = 0
    while tries < max_tries:
        guess = parse_guess(input(f"Guess a number from {low} to {high}: "), low, high)
        if guess is None:
            print(f"Please type a whole number from {low} to {high}.")
            continue
        tries += 1
        result = check_guess(secret, guess)
        print(result)
        if result == "correct":
            print(rate_attempts(tries))
            return True, tries
    print(f"Out of tries! The number was {secret}.")
    return False, tries


if __name__ == "__main__":
    play()
