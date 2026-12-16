"""Autograder for Lesson 1. Failure messages give hints, not answers."""


def test_print_banner(lesson, capsys):
    lesson.print_banner("Hi")
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 3, "print_banner should print exactly 3 lines: top, middle, bottom."
    assert lines[0] == lines[2], "The top and bottom lines should be identical."
    assert lines[1] == "* Hi *", f"The middle line looks like {lines[1]!r}. Check the spaces around the text."
    assert lines[0] == "*" * 6, "For 'Hi' the border should be 6 stars (text length + 4)."
    lesson.print_banner("Python")
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "*" * 10, "Your border should grow with the text. Use len(text)."


def test_make_greeting(lesson):
    result = lesson.make_greeting("Sam")
    assert result is not None, "make_greeting gives back None. Did you use 'return'?"
    assert result == "Hello, Sam! Welcome to Python.", f"Got {result!r}. Compare it with the docstring, letter by letter."
    assert lesson.make_greeting("Ana") == "Hello, Ana! Welcome to Python.", "Use the name that was passed in, not a fixed one."


def test_pet_summary(lesson):
    result = lesson.pet_summary("Rex", 3, "dog")
    assert result is not None, "pet_summary gives back None. Did you use 'return'?"
    assert result == "Rex is a 3-year-old dog.", f"Got {result!r}. Check the hyphen and the full stop."
    assert lesson.pet_summary("Mia", 10, "cat") == "Mia is a 10-year-old cat."


def test_dog_years(lesson):
    assert lesson.dog_years(3) == 21, "A 3 year old dog is 21 in dog years. Is it a multiplication?"
    assert lesson.dog_years(0) == 0
    assert lesson.dog_years(10) == 70


def test_rectangle_area(lesson):
    assert lesson.rectangle_area(3, 4) == 12, "Area of a rectangle: width times height."
    assert lesson.rectangle_area(5, 5) == 25
    assert lesson.rectangle_area(0, 9) == 0


def test_snack_total(lesson):
    result = lesson.snack_total(1.75, 2)
    assert isinstance(result, str), "snack_total should return text (a string) starting with '$'."
    assert result == "$3.50", f"Got {result!r}. Always show 2 decimals: look up the :.2f format."
    assert lesson.snack_total(2, 3) == "$6.00", "Whole numbers still need '.00' on the end."
