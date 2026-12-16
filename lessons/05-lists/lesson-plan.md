# Lesson 5: Lists

**Session length:** 50-60 minutes. **Prior knowledge:** Lessons 1-4.

## Learning objectives
1. Create a list and read items by index (starting at 0, negative indices).
2. Add with `append`, loop through a list, and use `len`.
3. Build a new list from an old one (filter / transform).
4. Explain that some operations change the original list and some make a new one.
5. Use `enumerate` or `range(len(...))` to get positions.

## Timing
| Min | Phase | What happens |
|-----|-------|--------------|
| 0-6 | Hook | Students write a shopping list on paper and number it from 0 ("computers start counting at zero, like floor 0 in some buildings"). Quick quiz: item at position 2? |
| 6-17 | Demo | Live-code `scores = [7, 3, 9]`, `scores[0]`, `scores[-1]`, `append`, `len`. Deliberate `scores[3]` -> IndexError; read the message together. Loop through and sum to build `average`. |
| 17-30 | Guided practice | `average` and `largest` together. Draw boxes in a row with indices underneath. Start `largest` at the first item, not 0 - ask why. |
| 30-50 | Independent practice | `count_over`, `remove_negatives`, `reverse_list`, `numbered`. |
| 50-55 | Wrap-up | "Odd one out": which of three code snippets changes the original list? Discuss. |

## Common misconceptions
- **First item is `[1]`.** Use the floor/index picture; show `[0]`.
- **`list2 = list1` makes a copy.** Change one, print both. Use `list(list1)` or a slice for a copy.
- **Modifying a list while looping over it.** Don't; build a new one instead (that is what `remove_negatives` practises).
- **`largest = 0` works for all lists.** Test with all-negative numbers.
- **`append` returns the new list.** `x = items.append(1)` makes `x` None.
- **Last index is `len(items)`.** It is `len(items) - 1`.

## Differentiation
- **Support:** hand students a "boxes in a row" template; allow them to write the loop version before trying slices; give `largest` skeleton with the variable line already there.
- **Extension:** `extensions.md` (second largest, unique values, simple statistics). Fast finishers explain slicing to a partner.
- **Inclusive examples:** have students list their own favourite foods/games/songs; avoid examples built on weight, grades-ranking of named people.

## Check for understanding
1. `x = ["a", "b", "c"]`. What is `x[1]`? `x[-1]`? -> "b" and "c".
2. What does `len([4, 5, 6])` return and what is the last valid index? -> 3; the last index is 2.
3. What is the error for `x[3]` and why? -> `IndexError`: there is no 4th item.
4. `a = [1, 2]`, `b = a`, `b.append(3)`. What is `a`? -> `[1, 2, 3]`; both names point to the same list.
5. Why start `largest` at the first item? -> If everything is negative, starting at 0 gives a wrong answer.

## Materials
Paper strips for the physical-list demo.
