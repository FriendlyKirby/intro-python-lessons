"""Shared test helper: loads the student's starter.py and gives friendly errors."""

import importlib.util
from pathlib import Path

import pytest


class Lesson:
    """Wraps the student's module so a missing function gives a hint, not a traceback."""

    def __init__(self, module):
        self._module = module

    def __getattr__(self, name):
        try:
            return getattr(self._module, name)
        except AttributeError:
            pytest.fail(
                f"I can't find a function called '{name}' in starter.py. "
                f"Check the spelling and that it starts with 'def {name}('.",
                pytrace=False,
            )


@pytest.fixture
def lesson(request):
    path = Path(request.fspath).parent / "starter.py"
    spec = importlib.util.spec_from_file_location("student_lesson", path)
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except SyntaxError as err:
        pytest.fail(
            f"Python can't read starter.py yet: {err.msg} on line {err.lineno}. "
            "Look at that line for a missing colon, quote, or bracket.",
            pytrace=False,
        )
    return Lesson(module)
