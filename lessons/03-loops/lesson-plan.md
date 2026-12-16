# Lesson 3: Loops

**Session length:** 50-60 minutes. **Prior knowledge:** Lessons 1-2.

## Learning objectives
1. Repeat code with `for i in range(...)` and explain what `range(1, n + 1)` produces.
2. Use an accumulator variable (`total = 0`, `total += i`).
3. Loop over the letters of a string.
4. Use a `while` loop when the number of repeats is not known, and avoid infinite loops.
5. Trace a loop with a table (iteration, variable values).

## Timing
| Min | Phase | What happens |
|-----|-------|--------------|
| 0-5 | Hook | Ask a volunteer to write "I will code" 100 times on the board. Stop at 3. "Computers never get bored. How do we tell it to repeat?" |
| 5-17 | Demo | Live-code `for i in range(5): print(i)`. Predict first (does it start at 0? stop at 5?). Then build `sum_to` with a tracing table on the whiteboard. Deliberately forget `total = 0` and read the error. |
| 17-30 | Guided practice | `count_up` and `sum_to` together. Students fill the trace table by hand for `sum_to(4)` before running. |
| 30-50 | Independent practice | `times_table`, `count_vowels`, `stars_triangle`, `countdown`, `doublings_until`. Pairs. |
| 50-55 | Wrap-up | Wave test: hold up fingers for how many times `for i in range(2, 6)` runs. Share one bug found. |

## Common misconceptions
- **`range(5)` includes 5.** Print it. `range(a, b)` stops *before* b. Use a "fence posts" picture.
- **Resetting the accumulator inside the loop.** Trace table shows the total reset to 0 each time.
- **Infinite `while` loops.** Teach Ctrl+C immediately and normalise it: "everybody makes one". Always ask "what changes each time round?"
- **Loop variable is special/"gets used up".** `i` is just a variable the loop sets for you.
- **Indentation: what's inside vs after the loop.** Compare two versions that print `Done!` inside and outside.
- **`for letter in text` gives numbers.** Print `letter` to show the characters.

## Differentiation
- **Support:** give a trace table with the first two rows filled; let them use `print(i)` inside loops to watch; provide the loop skeleton and ask only for the body.
- **Extension:** `extensions.md` (pyramid, prime check, FizzBuzz range). Fast finishers *predict* the output on paper before running.

## Check for understanding
1. How many times does `for i in range(3, 8)` run, and what are the values? -> 5 times: 3, 4, 5, 6, 7.
2. What is wrong with `while x > 0: print(x)` (x never changes)? -> Infinite loop: nothing changes `x`; add `x -= 1`.
3. Where does `total = 0` go and why? -> Before the loop, else it resets every time.
4. `for ch in "hey": print(ch)` prints what? -> h, e, y on separate lines.
5. When use `while` instead of `for`? -> When you don't know the number of repeats in advance (e.g. keep doubling until big enough).

## Materials
Tracing-table handout, whiteboard. This lesson is a good pick for the teaching video.
