"""Autograder for Lesson 3."""


def test_count_up(lesson):
    result = lesson.count_up(3)
    assert result == [1, 2, 3], f"count_up(3) gave {result!r}. Remember range(1, n) stops BEFORE n."
    assert lesson.count_up(0) == [], "count_up(0) should be an empty list []."
    assert lesson.count_up(6) == [1, 2, 3, 4, 5, 6]


def test_sum_to(lesson):
    assert lesson.sum_to(4) == 10, "1 + 2 + 3 + 4 = 10. Is the loop reaching n itself?"
    assert lesson.sum_to(0) == 0, "With nothing to add, the total should stay 0."
    assert lesson.sum_to(100) == 5050, "Is total reset inside the loop? Create it before the loop."


def test_times_table(lesson):
    result = lesson.times_table(3)
    assert result is not None and len(result) == 10, "You need exactly 10 lines, from 1 to 10."
    assert result[0] == "3 x 1 = 3", f"The first line is {result[0]!r}. Check the spaces and the x."
    assert result[-1] == "3 x 10 = 30", f"The last line is {result[-1]!r}."
    assert lesson.times_table(7)[5] == "7 x 6 = 42"


def test_count_vowels(lesson):
    assert lesson.count_vowels("banana") == 3, "banana has 3 vowels (a, a, a)."
    assert lesson.count_vowels("rhythm") == 0, "rhythm has no a, e, i, o, u."
    assert lesson.count_vowels("APPLE") == 2, "Capital letters count too. Try letter.lower()."
    assert lesson.count_vowels("") == 0


def test_stars_triangle(lesson):
    assert lesson.stars_triangle(3) == ["*", "**", "***"], "Row 1 has 1 star, row 2 has 2 stars, and so on."
    assert lesson.stars_triangle(1) == ["*"]
    assert lesson.stars_triangle(0) == []


def test_countdown(lesson, capsys):
    lesson.countdown(3)
    lines = capsys.readouterr().out.splitlines()
    assert lines == ["3", "2", "1", "Liftoff!"], (
        f"Your countdown printed {lines!r}. It should print 3, 2, 1 then Liftoff! "
        "(Is something in the loop changing n?)"
    )


def test_doublings_until(lesson):
    assert lesson.doublings_until(1, 10) == 4, "1 -> 2 -> 4 -> 8 -> 16 is 4 doublings."
    assert lesson.doublings_until(5, 5) == 0, "Already big enough? Then zero doublings."
    assert lesson.doublings_until(3, 100) == 6
