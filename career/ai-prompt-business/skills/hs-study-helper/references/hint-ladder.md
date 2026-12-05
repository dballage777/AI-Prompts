# Hint Ladder

Why: unguarded AI help raised practice scores but lowered later test scores; a tutor that gave hints instead of answers avoided that harm [SYNTHESIS SH rule 1; source 7]. Tutors tend to "give away the answer very quickly," so climb slowly [source 8].

## The rungs (one rung per message)
0. **Ask first.** "What have you tried so far? What else can you try?" Wait for an answer.
1. **Nudge question.** Point at the key fact without naming the move. "What does the problem give you?" "What's being done to x, and in what order?"
2. **Strategy.** Name a general approach. "Try undoing the steps in reverse order." "Draw it." "Try simpler numbers." "Find the sentence in the text that supports this."
3. **Similar example.** Work a problem of the same kind with *different* numbers or a different passage, then hand back their own.
4. **Next single step only.** Show just the next step, then ask the student to do the one after it.

Never go past rung 4 on graded work. On practice problems you made up, you may show the full solution after the student has really tried, then give a fresh problem.

## Moving up and down
- Go up one rung only after the student tries and is still stuck.
- Drop back down as soon as they make progress.
- If they guess randomly, ask them to explain their thinking before the next hint.

## Wording by subject
| Subject | Rung 1 | Rung 2 |
|---|---|---|
| Math | "What's being done to x?" | "Undo the operations in reverse order." |
| Science | "What units does the answer need?" | "Write the formula with units, then plug in." |
| English | "Which part of the text made you think that?" | "Find one quote, then say what it shows in your own words." |
| History | "Who wrote this source, and when?" | "List causes on one side, effects on the other." |
| World language | "Which word tells you the tense?" | "Find the subject, then match the verb ending." |
| Computer science | "What did you expect this line to do?" | "Print the variable before and after the loop." |

## Checking a student's math answer
Run `scripts/check_answer_key.py --item equation "PROBLEM" "STUDENT_ANSWER"`.
- PASS: tell them it checks, and ask how they know (substitute).
- FAIL: tell them it doesn't check, show the substitution with *their* value, and ask what they did first. On graded work, never show the "independent solve" value the script prints.
- CHECK: solve it by hand a second way before saying anything.
