# Intro Python Lessons

A six-lesson beginner Python course with lesson plans, practice files and an autograder. Built for teaching ages about 11-15 or any absolute beginner. It uses only the Python standard library.

## Who it's for
- **Students**: learn by filling in `starter.py` and running the tests to get friendly hints.
- **Instructors, TAs and volunteers**: each lesson has a ready-to-run plan with timing, misconceptions, differentiation and check-for-understanding questions with answers.

## Course outline
| # | Lesson | Big idea | Mini-challenge in `starter.py` |
|---|--------|----------|--------------------------------|
| 1 | `01-printing-and-variables` | `print`, variables, f-strings | banner, greeting, snack total |
| 2 | `02-input-and-conditionals` | `input()`, `if/elif/else`, `and`/`or` | grade letter, FizzBuzz, greeter |
| 3 | `03-loops` | `for`, `while`, accumulators | times table, vowel counter, countdown |
| 4 | `04-functions` | `def`, `return`, default values | temperature converter, `make_title` |
| 5 | `05-lists` | indexing, loops over lists, new vs changed lists | average, largest, filter |
| 6 | `06-mini-project-guessing-game` | combine everything | a full number-guessing game (text-adventure extension) |

Each lesson folder contains `lesson-plan.md`, `starter.py`, `solution.py`, `test_lesson.py` and `extensions.md`.

## Run a lesson (students)
1. Install Python 3.10 or newer and pytest: `python -m pip install pytest`
2. Open `lessons/03-loops/starter.py`, read the TODOs and write your code.
3. Check your work: `python -m pytest lessons/03-loops`
   or the friendly shortcut `python tools/check.py 3`.
   Run all lessons with `python -m pytest`.
4. Each failing test gives a hint. Get one test green at a time. Try the extension challenges when you're done.

Run your own code with `python lessons/03-loops/starter.py`.

## How instructors use it
- Open `lesson-plan.md` and follow the timing table (hook, demo, guided practice, independent practice, wrap-up).
- Live-code the demo, then work the first one or two functions together; students do the rest in pairs.
- Keep `solution.py` private from students until after the session.
- Use the check-for-understanding questions as an exit ticket; use `extensions.md` for fast finishers.
- Teaching philosophy and concrete practices: [`docs/teaching-approach.md`](docs/teaching-approach.md).
- A 3-5 minute teaching video script and recording checklist: [`teaching-video/`](teaching-video/).

## Verify the autograders (maintainers)
`python tools/verify.py` works on a temporary copy of the repo. It swaps each `solution.py` in and checks that every test passes, then checks that every test fails on the untouched `starter.py`. The same step runs in CI together with `ruff check .` (see `.github/workflows/ci.yml`).

## How the tests work
`conftest.py` loads `starter.py` from the lesson folder and gives a friendly message if a function is missing or the file has a syntax error. Tests call your functions with several inputs, so hard-coding one answer won't pass.

## Licence
MIT, see `LICENSE`.
