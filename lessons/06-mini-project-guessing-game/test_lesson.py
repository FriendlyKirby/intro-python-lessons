"""Autograder for Lesson 6 (the guessing game)."""

import pytest


def feed(monkeypatch, answers, secret=42):
    """Pretend the computer picked `secret` and the player typed `answers`."""
    typed = iter(answers)
    monkeypatch.setattr("random.randint", lambda a, b: secret)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(typed))


@pytest.mark.parametrize("secret, guess, expected", [(50, 10, "too low"), (50, 90, "too high"), (50, 50, "correct")])
def test_check_guess(lesson, secret, guess, expected):
    result = lesson.check_guess(secret, guess)
    assert result == expected, f"check_guess({secret}, {guess}) gave {result!r}; expected {expected!r}."


def test_parse_guess(lesson):
    cases = [("42", 42), (" 7 ", 7), ("1", 1), ("100", 100), ("abc", None), ("", None), ("0", None),
             ("101", None), ("-5", None), ("3.5", None)]
    for text, expected in cases:
        result = lesson.parse_guess(text, 1, 100)
        assert result == expected, (
            f"parse_guess({text!r}, 1, 100) gave {result!r}; expected {expected!r}. "
            "Think: is it all digits? Is it inside the range?"
        )
    assert lesson.parse_guess("5", 10, 20) is None, "Use the low and high that were passed in."


@pytest.mark.parametrize("tries, message", [(1, "Amazing!"), (4, "Amazing!"), (5, "Great job!"), (7, "Great job!"), (8, "You got there!")])
def test_rate_attempts(lesson, tries, message):
    assert lesson.rate_attempts(tries) == message, f"{tries} tries should give {message!r}."


def test_play_win_first_try(lesson, monkeypatch, capsys):
    feed(monkeypatch, ["42"])
    assert lesson.play() == (True, 1), "Winning on the first guess should return (True, 1)."
    assert "Amazing!" in capsys.readouterr().out, "Print the rating message when the player wins."


def test_play_hints_and_win(lesson, monkeypatch, capsys):
    feed(monkeypatch, ["10", "90", "42"])
    assert lesson.play() == (True, 3), "Three valid guesses, the last one correct: expect (True, 3)."
    out = capsys.readouterr().out
    assert "too low" in out and "too high" in out, "After a wrong guess, print whether it was too low or too high."


def test_play_invalid_input_is_free(lesson, monkeypatch, capsys):
    feed(monkeypatch, ["banana", "999", "42"])
    assert lesson.play() == (True, 1), "Invalid entries should NOT use up a try."
    assert "Please type a whole number from 1 to 100." in capsys.readouterr().out, (
        "Tell the player what went wrong when the entry is invalid."
    )


def test_play_runs_out_of_tries(lesson, monkeypatch, capsys):
    feed(monkeypatch, ["1", "2", "3"])
    assert lesson.play(max_tries=3) == (False, 3), "After 3 wrong guesses the game should end with (False, 3)."
    assert "Out of tries! The number was 42." in capsys.readouterr().out, (
        "When the player loses, reveal the secret number."
    )


def test_play_uses_custom_range(lesson, monkeypatch, capsys):
    seen = {}

    def fake_randint(a, b):
        seen["range"] = (a, b)
        return 5

    monkeypatch.setattr("random.randint", fake_randint)
    monkeypatch.setattr("builtins.input", lambda prompt="": "5")
    assert lesson.play(1, 10) == (True, 1)
    assert seen.get("range") == (1, 10), "Use random.randint(low, high) so the range can change."
