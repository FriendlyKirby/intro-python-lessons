"""Autograder for Lesson 4."""


def test_celsius_to_fahrenheit(lesson):
    result = lesson.celsius_to_fahrenheit(100)
    assert result is not None, "Your function gives back None. Use 'return', not 'print'."
    assert result == 212, f"100 C should be 212 F but got {result!r}. Check the formula: * 9 / 5 + 32."
    assert lesson.celsius_to_fahrenheit(0) == 32
    assert lesson.celsius_to_fahrenheit(-40) == -40


def test_is_even(lesson):
    assert lesson.is_even(4) is True, "4 is even, so return True."
    assert lesson.is_even(7) is False, "7 is odd, so return False."
    assert lesson.is_even(0) is True, "Zero counts as even."


def test_biggest_of_three(lesson):
    assert lesson.biggest_of_three(1, 2, 3) == 3
    assert lesson.biggest_of_three(9, 2, 3) == 9, "The biggest can be the first one too."
    assert lesson.biggest_of_three(1, 8, 3) == 8, "The biggest can be in the middle."
    assert lesson.biggest_of_three(-5, -2, -9) == -2, "Negative numbers work the same way."


def test_make_title(lesson):
    assert lesson.make_title("Kirby") == "Captain Kirby", "With no title given, use the default 'Captain'."
    assert lesson.make_title("Ada", "Dr.") == "Dr. Ada", "When a title is given, use it instead of the default."


def test_repeat_word(lesson):
    assert lesson.repeat_word("hi") == "hi hi", "By default: 2 times, joined by a space."
    assert lesson.repeat_word("na", 4, "-") == "na-na-na-na"
    assert lesson.repeat_word("a", 1) == "a", "Repeated once there should be no separator at all."
    assert lesson.repeat_word("go", 3, "") == "gogogo"


def test_describe_number(lesson):
    assert lesson.describe_number(7) == "7 is odd"
    assert lesson.describe_number(10) == "10 is even"
    assert lesson.describe_number(0) == "0 is even"
