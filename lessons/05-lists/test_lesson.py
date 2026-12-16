"""Autograder for Lesson 5."""


def test_average(lesson):
    assert lesson.average([2, 4, 6]) == 4, "(2 + 4 + 6) / 3 = 4. Did you divide by the length of the list?"
    assert lesson.average([5]) == 5
    assert lesson.average([]) == 0, "An empty list has nothing to divide by. Return 0 for it."


def test_largest(lesson):
    assert lesson.largest([3, 9, 2]) == 9, "The biggest is in the middle here. Check every item."
    assert lesson.largest([-4, -2, -9]) == -2, "If you start your biggest at 0, negative lists go wrong."
    assert lesson.largest([]) is None, "An empty list has no biggest item: return None."


def test_count_over(lesson):
    assert lesson.count_over([1, 5, 10, 15], 5) == 2, "Only 10 and 15 are over 5 (5 itself is not)."
    assert lesson.count_over([], 3) == 0
    assert lesson.count_over([1, 2], 10) == 0


def test_remove_negatives(lesson):
    original = [3, -1, 0, -7, 8]
    result = lesson.remove_negatives(original)
    assert result == [3, 0, 8], f"Got {result!r}. Zero is not negative, so it stays."
    assert original == [3, -1, 0, -7, 8], "Don't change the original list. Build a new one instead."


def test_reverse_list(lesson):
    original = [1, 2, 3]
    result = lesson.reverse_list(original)
    assert result == [3, 2, 1], f"Got {result!r}. The last item should come first."
    assert original == [1, 2, 3], "The original list should stay the same. Make a new list."
    assert lesson.reverse_list([]) == []


def test_numbered(lesson):
    assert lesson.numbered(["milk", "eggs"]) == ["1. milk", "2. eggs"], "Numbering starts at 1, not 0."
    assert lesson.numbered([]) == []
