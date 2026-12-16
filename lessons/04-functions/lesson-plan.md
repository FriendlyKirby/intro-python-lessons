# Lesson 4: Functions

**Session length:** 50-60 minutes. **Prior knowledge:** Lessons 1-3 (students have already been *filling in* functions; now they understand how they work).

## Learning objectives
1. Define a function with `def`, parameters and `return`.
2. Explain the difference between `print` and `return`.
3. Call a function from another function.
4. Use default parameter values.
5. Explain why we use functions (name an idea, reuse it, test it).

## Timing
| Min | Phase | What happens |
|-----|-------|--------------|
| 0-6 | Hook | "Recipe cards": give pairs a card "make_sandwich(filling)". One follows it with different fillings. Same steps, different input. That is a function. |
| 6-17 | Demo | Live-code `celsius_to_fahrenheit`. First version uses `print` and then `result = c_to_f(100) + 1` fails (None + 1). Switch to `return`. Show a function being called from another. |
| 17-30 | Guided practice | `is_even` and `make_title` (default value) together. Draw the "machine" diagram: input arrows, output arrow. |
| 30-50 | Independent practice | `biggest_of_three`, `repeat_word`, `describe_number` (calls `is_even`). |
| 50-55 | Wrap-up | "Teach it back": each student explains `return` to their partner in 20 seconds. |

## Common misconceptions
- **`print` = `return`.** The `None + 1` demo is the cure. "print is for people, return is for the program."
- **Defining a function runs it.** Defining writes the recipe; calling cooks. Step through with a debugger-style arrow on paper.
- **Parameters and variables outside have to share names.** Rename the parameter to `banana`; it still works.
- **Code after `return` runs.** Show a `print` after `return` that never appears.
- **Variables inside a function are visible outside.** Show the `NameError`; "the function's room is private".
- **Forgetting to call the function.** The file runs and nothing happens. Add a call line.

## Differentiation
- **Support:** let students write the function *call* first (what would you like to use?), then the definition. Provide worked example of `return`.
- **Extension:** `extensions.md` (docstrings, a function that calls others, simple unit conversions). Ask fast finishers to write one more test for a classmate's function.

## Check for understanding
1. What does `def add(a, b): print(a + b)` give back if you write `x = add(1, 2)`? -> `None`; it printed 3 but returned nothing.
2. What are the parameters and the arguments in `greet("Sam")` for `def greet(name)`? -> `name` is the parameter; `"Sam"` is the argument.
3. What does `make_title("Ada")` give if the default is "Captain"? -> "Captain Ada".
4. Why write `is_even` as a function instead of repeating `n % 2 == 0`? -> A name explains the idea, we can reuse it and test it once.
5. What happens to code written after a `return` line in the same block? -> It never runs.

## Materials
Recipe cards, machine-diagram handout.
