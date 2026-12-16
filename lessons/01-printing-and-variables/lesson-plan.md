# Lesson 1: Printing and variables

**Session length:** 50 minutes (scales to 45-60). **Prior knowledge:** none.

## Learning objectives
By the end, students can:
1. Use `print()` to show text and numbers.
2. Store values in variables and explain "a variable is a labelled box".
3. Build sentences from variables with f-strings.
4. Tell text (`"7"`) from numbers (`7`) and predict what `+` does to each.
5. Run a `.py` file and read a simple error message.

## Timing
| Min | Phase | What happens |
|-----|-------|--------------|
| 0-5 | Hook | Show a one-line program that prints a banner with the class's names. "By the end you will make this yourself." Ask: what do you think `print` does? |
| 5-15 | Demo (live coding) | Type `print("Hello")`. Make a deliberate typo (`pritn`) and read the error aloud together. Then `name = "Sam"`, `age = 12`, `print(f"{name} is {age}")`. Change `age`, rerun: "the box changed". |
| 15-27 | Guided practice | Together, do `make_greeting` and `dog_years` in `starter.py`. Students type; instructor narrates thinking. Pairs: one driver, one navigator, swap at the whiteboard cue. |
| 27-45 | Independent practice | Remaining functions in `starter.py` (`print_banner`, `pet_summary`, `rectangle_area`, `snack_total`). Run `python -m pytest lessons/01-printing-and-variables` after each one. |
| 45-50 | Wrap-up | Check-for-understanding questions below (thumbs up/sideways/down). Each student names one thing that surprised them. |

## Common misconceptions
- **"A variable is the name, so `name = "Sam"` prints Sam."** Assignment stores; only `print` shows. Demo: run a line `x = 5` and nothing appears.
- **"`print` and `return` are the same."** Here we only introduce `return` as "hands the answer back". Contrast in lesson 4. If a student asks, say "print shows it to a human, return gives it to the program".
- **`"5" + "5"` is 10.** Show it prints `55`. Say "quotes mean text, and text sticks together". Fix with `int()` or an f-string.
- **Forgetting quotes/brackets.** Make this normal: errors are information, not failure. Read the line number together.
- **Variables are equations (`x = x + 1` is nonsense).** Use the box picture: take the old value out, add 1, put the new one back.

## Differentiation
- **Support:** give a half-finished line to complete; pair with a patient partner; let them use the sentence frames in the docstrings. Tell them to get *one* test green before the next.
- **Extension:** see `extensions.md`. Fast finishers add a second banner style or help a neighbour *by asking questions, not typing for them*.
- **Accessibility:** large font in the editor, high contrast theme, printed copy of the cheat-sheet (`print`, `=`, f-string).

## Check for understanding
1. What does this print? `x = 3` then `x = 5` then `print(x)` -> **5** (the old value is replaced).
2. What is the difference between `print("name")` and `print(name)`? -> The first prints the word name; the second prints whatever is stored in the variable.
3. What is the output of `print("2" + "3")`? -> **23**, because quotes mean text and text is joined, not added.
4. Why is `f"{age}"` useful? -> It drops a variable's value into a sentence (and converts numbers to text for you).
5. A program says `NameError: name 'nme' is not defined`. What do you check first? -> Spelling of the variable.

## Materials
Projector, Python 3.10+ (or an online editor if installs are blocked), printed cheat-sheet.
