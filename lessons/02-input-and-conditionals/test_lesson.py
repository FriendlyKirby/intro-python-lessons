"""Autograder for Lesson 2."""

import pytest


def test_sign_of(lesson):
    assert lesson.sign_of(5) == "positive", "sign_of(5) should say 'positive'."
    assert lesson.sign_of(-2) == "negative", "sign_of(-2) should say 'negative'."
    assert lesson.sign_of(0) == "zero", "Zero is neither positive nor negative. Does your else handle it?"


@pytest.mark.parametrize(
    "score, letter",
    [(100, "A"), (90, "A"), (89, "B"), (80, "B"), (75, "C"), (70, "C"), (65, "D"), (60, "D"), (59, "F"), (0, "F")],
)
def test_grade_letter(lesson, score, letter):
    result = lesson.grade_letter(score)
    assert result == letter, (
        f"grade_letter({score}) gave {result!r} but should be {letter!r}. "
        "Check the boundaries: is it > or >= ?"
    )


@pytest.mark.parametrize(
    "height, age, expected",
    [(130, 10, True), (120, 8, True), (119, 10, False), (130, 7, False), (100, 5, False)],
)
def test_can_ride(lesson, height, age, expected):
    result = lesson.can_ride(height, age)
    assert result is expected, (
        f"can_ride({height}, {age}) should be {expected}. "
        "Both rules must be true at once. Which word means 'both'?"
    )


@pytest.mark.parametrize(
    "n, expected", [(1, "1"), (3, "Fizz"), (5, "Buzz"), (10, "Buzz"), (9, "Fizz"), (15, "FizzBuzz"), (30, "FizzBuzz")]
)
def test_fizz_word(lesson, n, expected):
    result = lesson.fizz_word(n)
    assert result == expected, (
        f"fizz_word({n}) gave {result!r} but should be {expected!r}. "
        "Hint: if 15 says 'Fizz', your checks are in the wrong order."
    )


@pytest.mark.parametrize(
    "mood, keyword",
    [("good", "Great to hear, Sam!"), ("GOOD", "Great to hear, Sam!"), ("bad", "Sorry to hear that, Sam."),
     ("meh", "Thanks for sharing, Sam.")],
)
def test_greeter(lesson, monkeypatch, capsys, mood, keyword):
    answers = iter(["Sam", mood])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    lesson.greeter()
    out = capsys.readouterr().out
    assert keyword in out, (
        f"With the mood {mood!r} I expected the program to print {keyword!r} but it printed {out!r}. "
        "Is the name in the message? Did you use .lower()?"
    )
