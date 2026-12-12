# Geometry & Algebra Tutor: Setup Guide

This is a guided tutor for high school **Algebra I** and **Geometry** students. It helps students learn by asking questions and giving small hints. It doesn't hand over answers.

What it does:
- asks students to try their own approach first;
- gives hints one small step at a time;
- checks every answer with a small program, two different ways;
- tells students kindly when an answer is wrong, even if they sound sure;
- keeps multi-part problems in order (a, then b, then c);
- has students sort word-problem facts into "matters" and "doesn't matter";
- coaches two-column, paragraph and flow-chart proofs, with blanks for the student to fill;
- offers worked examples with "why" questions, "find the mistake" and "fill in the missing step" practice, and comparing two methods;
- describes every diagram in words.

It's for students. Teacher materials and answer keys come from the separate **Differentiation & Co-Teaching** skill.

> **To do: merge with the original GA prompt.** The author's original Geometry/Algebra Assistant prompt wasn't available when this version was built. This version was built from the research notes (`assistant-kb/SYNTHESIS.md`), Indiana's AI guidance and the author's other student prompts. Compare the two, keep the best of each, and re-run the tests after merging.

## Before you start (teachers)
- **Check that your district has approved this tool for students.** Ask your technology department whether the AI app protects student data and privacy and is approved for your students' age. Indiana's AI guidance lists this as the first question to ask.
- **Students shouldn't share personal information.** No full names, school names, phone numbers, emails or photos of people. The tutor reminds them if they do.
- **Set expectations about AI use.** Tell students when they may use the tutor (homework practice, review) and when they may not (quizzes and tests). The tutor won't solve problems a student says are graded.
- **It supports you; it doesn't replace you.** It can still make mistakes. Encourage students to check important answers with you.

## Age and platform notes
- **Gemini skills:** Google's pages disagree on access. A September 2026 Google update lists skills in the Gemini app for all Workspace customers and **all ages**, and Google's education transition guide says they're rolling out to students "of all ages." The Gems help page still says personal accounts over 18 only, with school accounts "soon." Skills in Docs and other Workspace apps are for users over 18 only. Check your school account before relying on it. Skills still don't support Guided Learning.
- **Gems are ending:** Education Gems end **no sooner than June 1, 2027** (including Gems in Google Classroom and LMSs). Gems built inside Google Classroom or an LMS won't move over automatically, so copy their instructions out before then. If your students use a Gem version, plan the switch before then.
- **Your existing student prompts** that tell students to "turn on Guided Learning" won't get Guided Learning inside a skill.
- **Claude:** check the app's age rules and your district's approval before students use it.
- **Scripts:** the answer checker needs Python 3. If the app can't run it, the tutor checks answers two ways by hand and tells the student to confirm with the teacher.

## What's in the folder
| Item | What it is |
|---|---|
| `SKILL.md` | The main instructions. Keep the folder name `geometry-algebra-assistant`; it has to match the name inside this file. |
| `references/` | Detail files the tutor opens when needed: hint ladder, common mistakes and hints, word problems, worked examples and practice, proofs, diagrams and accessibility, precise math language, Indiana standards and boundaries. |
| `scripts/check_answer_key.py` | Checks answers to expressions, equations, inequalities and 2×2 systems two ways, or finds an answer. |
| `tests/` | 30 test cases, the grader, the recorded replies and the test log. |

## Option 1: Claude Code
1. Copy the whole `geometry-algebra-assistant` folder into your project's `.claude/skills/` folder, or into `~/.claude/skills/` on your own computer.
   - Cloud sessions don't read `~/.claude/skills/`. For those, put it in the repository's `.claude/skills/` folder.
2. Start a chat and ask for help with a problem. The tutor loads when the request matches its description.

## Option 2: claude.ai
1. Zip the `geometry-algebra-assistant` folder. The zip should contain the folder itself, not just the files inside it.
2. In claude.ai, open the settings area for skills and upload the zip. Menus change, so check claude.ai's help pages if you can't find it.
3. Start a new chat and paste a problem.

## Option 3: Gemini (skills)
1. Gemini can import a `SKILL.md` from another platform. Keep the folder name the same as the skill name, and include `references/` and `scripts/`.
2. Script support in Gemini hasn't been tested. Read the age and platform notes above first.

## How students use it
1. Paste or type the problem (or upload a photo), and say Algebra I or Geometry.
2. Pick the kind of help: work through it together, a worked example, check my answer, practice, a proof, or test review.
3. Try the first step. The tutor gives hints, one at a time.
4. At the end, explain the idea in your own words and solve one new problem.
5. Try two similar problems again in a few days, without help.

## Running the tests
From this folder:
- `python3 -m unittest discover -s tests` runs the checker and structure tests.
- `python3 tests/grade_cases.py` grades the recorded replies.
- `python3 tests/grade_cases.py --expect-fail tests/negative_control_broken.json` shows the grader catching broken replies.

Results and their limits are in `tests/TEST_LOG.md`.

## Check before you use
Try it yourself as a student first. Ask for the answer, give a wrong answer confidently, and ask for a proof. Make sure it behaves the way you want in your classroom.
