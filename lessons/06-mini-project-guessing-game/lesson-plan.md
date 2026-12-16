# Lesson 6: Mini project - the guessing game

**Session length:** 60 minutes (or split over two sessions). **Prior knowledge:** Lessons 1-5.

## Learning objectives
1. Combine variables, input, conditionals, loops and functions in one program.
2. Break a bigger problem into small functions that can be tested separately.
3. Handle bad input without crashing.
4. Test and debug the whole program by playing it, and by running the autograder.
5. Present and explain their own code to a peer.

## Timing
| Min | Phase | What happens |
|-----|-------|--------------|
| 0-6 | Hook | Play the game live against the class: the teacher thinks of a number, the students guess. Ask "what strategy found it fastest?" (halving). |
| 6-15 | Demo | Whiteboard the plan: *what pieces do we need?* (pick secret, ask, check, count tries, end). Map each to a function. Live-code `check_guess` and deliberately make it say "too high" for a low number; find it by testing. |
| 15-25 | Guided practice | `parse_guess` and `rate_attempts` together; show how a bad entry would crash `int("abc")`. |
| 25-50 | Independent practice | `play()` in pairs. Runs of the autograder after each step. Instructor circulates and uses the question ladder: "What did you expect? What happened? What's the first line where they differ?" |
| 50-60 | Wrap-up / share | Pairs demo their game to another pair. Two-stars-and-a-wish feedback. Finish with the course reflection: what was hardest in six lessons? |

## Common misconceptions
- **"Everything in one big block is simpler."** Show how the tests can check `check_guess` alone.
- **`while True` without a `break`/`return`.** Ask "where does the loop end?" before running.
- **Counting tries wrongly (counting invalid entries, off by one).** Trace with a short script: wrong, bad text, correct.
- **`random.randint` called inside the loop** - secret changes every time! Play it to see the symptom.
- **Treating failing tests as failure.** Frame a red test as "a hint from the computer".

## Differentiation
- **Support:** give a partially built `play()` with the loop skeleton, then fade it; allow lower `max_tries` or a smaller range so the game is easy to test manually.
- **Extension:** `extensions.md` - text adventure (the headline extension), replay loop, a computer-guesses mode, high score list.
- **Collaboration:** pairs; roles of driver and navigator swap every 10 minutes.

## Check for understanding
1. Why does an invalid entry not use up a try? -> It's a typo, not a guess; the game stays fair.
2. What's the best strategy for 1-100 and how many tries does it need at most? -> Guess the middle each time; at most 7 tries.
3. Which function would you test first if the game says "too high" for a low guess? -> `check_guess`.
4. Why is the secret picked *before* the loop? -> Otherwise it changes every time.
5. Name a place in your code where you used each of: a variable, a conditional, a loop, a function. -> Open-ended; check each is correct.

## Materials
Slips of paper for the live-game hook, a visible "plan" whiteboard area.
