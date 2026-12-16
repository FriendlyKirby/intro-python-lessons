# Lesson 2: Input and conditionals

**Session length:** 50-60 minutes. **Prior knowledge:** Lesson 1.

## Learning objectives
1. Read what the user types with `input()` and know it always arrives as text.
2. Compare values with `==`, `!=`, `<`, `>`, `<=`, `>=`.
3. Make decisions with `if` / `elif` / `else`, including correct indentation.
4. Combine conditions with `and`, `or`.
5. Trace a program by hand and predict which branch runs.

## Timing
| Min | Phase | What happens |
|-----|-------|--------------|
| 0-6 | Hook | "Human computer" game: students stand; the teacher reads rules ("if your birthday is in summer sit down, else stay"). Reveal: that is an `if`. |
| 6-16 | Demo | Live-code a ride-height checker with `input()`. Deliberately forget the colon, then forget to indent, then compare `"130" >= 120` (TypeError) and fix with `int()`. |
| 16-30 | Guided practice | Do `sign_of` and `grade_letter` together. Students trace `grade_letter(75)` on paper first. |
| 30-50 | Independent practice | `can_ride`, `fizz_word`, `greeter` in `starter.py`. Pairs swap driver every function. |
| 50-55 | Wrap-up | Exit ticket: write one rule from your day as an `if` statement. |

## Common misconceptions
- **`=` vs `==`.** One stores, two ask. Say "is equal to?" aloud for `==`.
- **Checking the biggest condition last** (`score >= 60` before `score >= 90`). Trace `grade_letter(95)` by hand and see which branch fires first.
- **Every `if` in a row all run.** Contrast a chain of `if`s with `if/elif/else` using a trace table.
- **`input()` returns a number.** Show `type(age)`. Fix with `int(...)`.
- **Indentation is decoration.** Show the same code with a line pulled out of the block.
- **`if x == 1 or 2`.** Write it as two full comparisons; ask what the computer reads.

## Differentiation
- **Support:** provide a flowchart for the function; let them solve the first branch only and run the tests (some will pass partway - celebrate it); sentence stems for tracing.
- **Extension:** `extensions.md` (leap years, rock-paper-scissors). Ask fast finishers to write a *failing* test case for a classmate's code.

## Check for understanding
1. What is the type of `input()`'s result? -> Always text (`str`), even if the user types digits.
2. What is `5 == 5.0`? -> True. `5 = 5` is an error: `=` stores.
3. `x = 10` ... `if x > 5: print("A")` ... `elif x > 8: print("B")`. What prints? -> Only **A**; once a branch runs the rest are skipped.
4. Why does `fizz_word(15)` need the "both" check first? -> 15 would match "divisible by 3" first and stop.
5. Which fixes `age = input()` then `age >= 18`? -> `age = int(input())`.

## Materials
Index cards for the "human computer" game, tracing-table handout.
