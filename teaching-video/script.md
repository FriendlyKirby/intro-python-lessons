# Teaching video script: "Make the computer do the boring part" (loops)

**Target length:** 4 minutes (acceptable range 3-5). **Audience:** a Grade 8 student who has never coded. **One idea:** a loop repeats instructions so you don't have to.
**Speaking pace:** about 130 words a minute. Speak to the camera as if to one person. Smile on the hook. Say it in your own words - the script is a guide, not something to read word for word.

| Time | On screen | What to say |
|------|-----------|-------------|
| 0:00-0:25 | You on camera, a sheet of paper with "I love science" written 3 times | "Hi! Imagine your teacher says: write 'I love science' one hundred times. Your hand would hurt, right? Computers never get tired, so today I'll show you how to make one do the boring part for you. It's called a loop, and by the end you'll write one yourself." |
| 0:25-0:50 | Screen recording: editor, big font. Type `print("I love science")` once | "Here's one line of Python. It prints one sentence. If we want five, we could copy and paste it five times..." (paste it five times) "...but 100 times? And what if I want to change the sentence? That's a lot of work." |
| 0:50-1:40 | Delete the lines. Type a for loop slowly, saying each part out loud. Run it | "Instead, I'll write this: `for i in range(5):` then, indented, `print("I love science")`. 'for' means 'repeat'. 'range(5)' means 'five times'. The indent, the little gap, says which lines belong inside the loop. Let's run it. Five lines! Now I change 5 to 100, run, and... a hundred lines in less than a blink." |
| 1:40-2:40 | Change to `print(i, "I love science")`. Run. Pause on the output. Draw `0 1 2 3 4` on paper or a text overlay | "Here's a secret: `i` is a variable that counts for us. Look at the output: it starts at zero, not one, and stops at four. Computers like to start counting at zero. Five numbers, but the last one is four. Let me ask you: if I write `range(3)`, what will `i` be? Pause the video and guess." (3-second pause) "Zero, one, two. If you got it, great. If not, that's completely normal - this trips everyone up at first." |
| 2:40-3:20 | Make a deliberate mistake: forget the indent on the print line, run, show the error. Then fix it | "Let me make a mistake on purpose, because everyone makes them. I'll take away the indent... and Python says 'expected an indented block'. It isn't angry, it's giving me a clue. I put the indent back, and it works. Mistakes are part of coding, not a sign you're bad at it." |
| 3:20-3:50 | Edit to `for i in range(1, 6): print(i, "x 3 =", i * 3)`. Run: a times table | "Last step: loops can do maths for us. This one writes the three times table. One short loop instead of five lines of typing. That is the power of loops: write it once, run it as many times as you like." |
| 3:50-4:10 | You on camera, with the code visible if possible | "Quick check for you. How many times will `for i in range(4): print('hi')` print hi? ... Four times. And what's the last value of `i` in `range(4)`? Three! If you got those, you understand loops. Try changing the numbers yourself, and see what happens. Thanks for watching!" |

## Closing check-for-understanding (say it on camera)
- Q1: "How many times will `for i in range(4): print('hi')` print?" Answer: 4.
- Q2: "What is the last value of `i` in `range(4)`?" Answer: 3.
Leave a visible 3-second pause after each question.

## Why this works (for your notes, not for the video)
- Hook with a relatable pain (writing lines), a worked example, a prediction question, a deliberate mistake that is normalised, and a short check at the end.
- Everything on screen is large, one idea at a time, no jargon unexplained ("variable" is said as "a box that holds a value").
- Practise once with a stopwatch. If you run over 5:00, cut the times-table section. If under 3:00, slow down and add a second prediction question.

## Files
- Code to type on screen: `lessons/03-loops/solution.py` has the full lesson; the video only needs the 5-line snippets above.
- See `recording-checklist.md` for set-up.
