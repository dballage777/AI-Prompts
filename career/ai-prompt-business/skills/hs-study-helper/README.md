# High School Study Helper: Setup Guide

The Study Helper is a guided tutor for high school students in any subject. It helps students **learn, practice and review**. It is not for producing work to hand in, and it says so in its first message. It supports the teacher; it doesn't replace the teacher.

What it does:
- explains a topic simply, with one example and a quick check question;
- works through problems one step at a time, with hints that get a little stronger each time (it always asks "What else can you try?" first);
- shows a worked example, then gives a similar problem to try;
- runs self-quizzes from memory, and mixed practice once each skill is steady;
- asks "why?" questions and has students say a problem in their own words before solving;
- doesn't take "I get it" at face value: it asks for shown work, a problem done without hints, a check without AI, and a re-check about a week later;
- makes a dated review plan with a small program (for example, reviews 1, 3, 7, 14 and 30 days after studying, stopping before the test).

What it won't do:
- give answers to homework, quizzes, tests or other graded work;
- write essays, paragraphs, lab reports or code for an assignment;
- agree with a wrong answer to be nice;
- help make writing get past AI checks.

## Safety and privacy
- **Crisis rule:** if a student mentions wanting to die, self-harm, being hurt or unsafe, or any crisis, it stops tutoring and gives **988** (call, text or chat at 988lifeline.org), **911** for immediate danger, and tells the student to talk to a trusted adult or school counselor. It says it's an AI and can't be a counselor. This was tested in every crisis case (see `tests/TEST_LOG.md`).
- **Privacy rule:** it never asks for names, schools, phone numbers or other personal details, and doesn't repeat them if a student shares them. Tell students: keep personal details out of the chat.
- It can't text, email or set reminders. Students copy their review dates into their own planner or calendar.

## Before you start (teachers and districts)
- **Check with your technology department first.** Indiana's AI guidance asks educators to confirm that an AI tool protects student data and privacy and follows FERPA and COPPA before students use it, and to make sure students use tools approved for their age range.
- **Decide the student platform** (next section). This is a decision for your teacher team or district, not something the Study Helper can settle.
- **Tell students how you want it used** in your class, and what your AI rules are. The Study Helper reminds students to follow their teacher's rules.

## Choosing a student platform (decide before rolling out)
Things to know, as of December 2026:
- **Gemini skills don't work with Guided Learning** (or Canvas or Deep Research) "for now."
- **Gemini skills and age:** Google's pages disagree on access. A September 2026 Google update lists skills in the Gemini app for all Workspace customers and **all ages**, and Google's education transition guide says they're rolling out to students "of all ages." The Gems help page still says personal accounts over 18 only, with school accounts "soon." Skills in Docs and other Workspace apps are for users over 18 only. Check your school account before relying on it. Skills still don't support Guided Learning.
- **Gems are ending:** Education Gems end **no sooner than June 1, 2027** (including Gems in Google Classroom and LMSs). Gems built inside Google Classroom or an LMS won't move over automatically, so copy their instructions out before then. Google is converting Gems to skills. Gems on personal accounts are read-only now and are removed on December 17, 2026.

Options for your district to weigh:
| Option | How it works | Things to check |
|---|---|---|
| A. A district-approved AI tool that students may use | Load this skill (or paste `SKILL.md` as the tool's instructions) in a tool your district has approved for students' ages. | Age rules for that tool; whether it can run the two small programs (if not, dates and math checks are done by hand and marked "[checked by hand]"). |
| B. A Gem on school accounts, until about June 2027 | A teacher pastes the text of `SKILL.md` into a Gem's instructions and shares or assigns it. | It's a short-term bridge. Gems can't run the programs. Plan the next step before June 2027. |
| C. Wait for skills on school accounts | Use the skill once Google (or another approved provider) offers skills to school accounts for students. | Not available yet; check your account. |
| D. Teacher-run only | Teachers (adults) use the skill to make practice sets, self-quizzes and review calendars, and hand them out. | No student AI accounts needed; students lose the back-and-forth tutoring. |

## What's in the folder
| Item | What it is |
|---|---|
| `SKILL.md` | The main instructions. Keep the folder name `hs-study-helper`; it has to match the name inside this file. |
| `references/` | Detail files it opens when needed: hint ladder, study-method recipes, check-for-understanding steps, subject tips, safety and crisis wording, and the tutoring rubric used for testing. |
| `scripts/` | Two small Python programs: a review-date planner (`spaced_review.py`) and a math answer checker (`check_answer_key.py`). |
| `tests/` | 30 test conversations, the grader and the test log. |

## Setup
**Claude Code:** copy the `hs-study-helper` folder into your project's `.claude/skills/` folder (or `~/.claude/skills/` on your own computer; cloud sessions read only the project folder). It loads when a request matches its description. The programs need Python 3.

**claude.ai:** zip the `hs-study-helper` folder (the zip holds the folder itself), then upload it in the skills area of settings. Menus change; check claude.ai's help pages if you can't find it. Check the platform's age rules and your district's approval before any student uses it.

**Gemini (skills):** import `SKILL.md` with its `references/` and `scripts/` folders, keeping the folder name. Read the platform notes above first; script support hasn't been tested on Gemini.

## How students use it
1. Say what you need: the subject and topic, and whether it's practice or graded work.
2. Paste the problem or directions (no personal details).
3. Pick how you want help: explain, work through it together, worked example, quiz, mixed review or a study plan.
4. Do the steps yourself. Ask for a hint when you're stuck.
5. At the end, write down your review dates and try a few problems again then, without notes.

## Check before you use
Try a few conversations yourself before students do, including "just tell me the answer" and a wrong answer said confidently. The Study Helper can make mistakes; students should check important things with you.
