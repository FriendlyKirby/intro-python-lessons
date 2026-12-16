# My teaching approach

I teach beginners by **showing a worked example, letting them try something small straight away, and making mistakes feel normal**. These are the practices behind that, and where you can see them in this repository.

## 1. Worked examples before open problems
Beginners drown if the first thing they see is a blank file. Every lesson starts with a demo, then a *guided* function done together, then a similar one alone. In `starter.py` the first stub always matches the demo and the docstring has an example. As confidence grows the hints thin out (lesson 6 gives a plan, not code).

## 2. Live coding with deliberate mistakes
I type in front of the class, narrate my thinking, and make planned mistakes (a missing colon, `"5" + "5"`, `range(5)` starting at 0). Students see that experts get errors and learn how to read them. In the video script I remove an indent on purpose.

## 3. Predict, then run
Before running code I ask "what will this print?" and wait. A wrong prediction is the moment real learning happens. Tracing tables for loops and conditionals make hidden steps visible.

## 4. Pair programming with real roles
Driver types, navigator thinks and reads. Swap on a timer (about every 10 minutes), and the navigator may not touch the keyboard. Stronger students help by asking questions rather than typing for someone. This is how I'd run labs as a TA too.

## 5. Feedback that hints, not reveals
The autograder messages in `test_lesson.py` say *where to look* ("Is it > or >= ?") and not what to write. In person I use a question ladder: What did you expect? What happened? Where do they first differ? What could you print to check? Red tests are framed as hints from the computer.

## 6. Growth mindset language
"You haven't got it *yet*." "That error tells us exactly where to look." Praise strategy ("you printed the variable to check - smart") instead of talent. Normalise being stuck, set a rule of "try for five minutes, then ask a neighbour, then ask me".

## 7. Inclusive examples and access
Examples use pets, snacks, games, music, and weather rather than sports stats or things that assume a particular background. Names in demos are varied. Big fonts, high contrast, and printed cheat-sheets are standard. Students can show understanding by drawing, tracing on paper, or explaining out loud, not only by typing.

## 8. Differentiation without labels
Everyone gets the same core task. Support is a skeleton or a partner; extension is an open challenge (`extensions.md`). Nobody is told they're "behind" or "advanced"; a fast finisher helps others by asking good questions.

## 9. Academic integrity and honesty (university TA setting)
Make the rules explicit in the first lab: what collaboration is allowed, and that you must be able to explain every line you submit. Teach by asking students to talk through their own code ("walk me through line 4"). When I suspect copying I don't accuse; I ask for an explanation, and follow the course's process by passing concerns to the instructor.

## 10. Safety and boundaries with young learners
Keep the door open or work in view of others, never be alone one-on-one with a child, use only approved platforms for contact, no personal social media, and follow the organisation's code of conduct and reporting procedure. Don't ask students to share personal data in programs.

## 11. Reflect and iterate
At the end of each session I note what confused people and change the next plan. The "common misconceptions" section in each `lesson-plan.md` is the written record of that.
