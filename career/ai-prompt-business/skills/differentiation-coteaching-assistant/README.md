# Differentiation, Reteaching & Co-Teaching Assistant: Setup Guide

This assistant helps high school teachers turn their own lessons, worksheets, tests and readings into:
- tiered versions with the same learning goal;
- reteach mini-lessons;
- extension tasks;
- small-group plans;
- leveled readings;
- accessible tests with retakes;
- English-learner supports;
- feedback comments;
- co-taught lesson plans.

It checks math answer keys with a small program and gives reading levels as rough estimates. Everything it makes is a draft for you to review.

## Before you start
- **Check that your district has approved this tool.** Ask your technology department whether the AI app you plan to use is approved and protects student data. Indiana's AI guidance asks teachers to confirm this first.
- **Don't paste student names, ID numbers, grades tied to names, or IEP or 504 details.** Use "Student A" or remove names first. The assistant works from patterns and counts.
- **What it won't do:** it won't draft IEPs, 504 plans, behavior plans or progress reports, and it won't recommend AI detectors.

## What's in the folder
| Item | What it is |
|---|---|
| `SKILL.md` | The main instructions. Keep the folder name `differentiation-coteaching-assistant`; it has to match the name inside this file. |
| `references/` | Detail files the assistant opens when it needs them: build recipes, quality check, standards, UDL tags, precise math language, common mistakes, feedback rules and boundaries. |
| `scripts/` | Two small Python programs: an answer-key checker and a reading-level estimate. |
| `tests/` | The test cases and the test log (evidence that it was checked). |

## Option 1: Claude Code
1. Copy the whole `differentiation-coteaching-assistant` folder into your project's `.claude/skills/` folder, or into `~/.claude/skills/` on your own computer.
   - Cloud sessions don't read `~/.claude/skills/`. For those, put it in the repository's `.claude/skills/` folder.
2. Start a chat and say what you need, for example "Make three tiers of this worksheet." The assistant loads when your request matches its description.
3. The scripts run automatically. They need Python 3, which is usually already installed.

## Option 2: claude.ai
1. Zip the `differentiation-coteaching-assistant` folder. The zip should contain the folder itself, not just the files inside it.
2. In claude.ai, open the settings area for skills and upload the zip. Menus change, so check claude.ai's help pages if you can't find it.
3. Start a new chat and ask for what you need.

## Option 3: Gemini (skills)
1. Gemini can import a `SKILL.md` from another platform (Mac app and web).
2. Keep the folder name the same as the skill name, and include the `references/` and `scripts/` folders. A skill can hold up to 100 MB of files.
3. Upload the folder at gemini.google.com or in the Mac app. Delete any `__pycache__` folder first; Gemini rejects hidden files like `.pyc`.
4. Gemini accepts `.py` script files, and these scripts don't need the internet, which Gemini requires. Whether Gemini actually runs them hasn't been tested yet. If the scripts don't run, the assistant checks keys by hand and marks them `[VERIFY: checked by hand only]`. Re-solve those items yourself.
5. **Gems are ending:** for education accounts, no sooner than **June 1, 2027**. Google is converting Gems to skills, which is why this version is a skill. Gems you built inside Google Classroom won't move over automatically, so copy their instructions out. Google's pages disagree on when school accounts get skills (late 2026 or later), so check what your account offers.

## How to use it
1. Say what you want: differentiate, reteach, challenge, co-teach, or feedback comments.
2. Upload or paste your material, with names removed.
3. Confirm the goal and, for Indiana, the standard code. Use the **2023** codes this school year; the 2026 codes start in 2027–28.
4. Pick from the short list of options. Approve the plan, and it builds the materials.
5. Read the **Check summary** at the end: which keys the script verified, which items are marked [VERIFY], and the approximate reading levels.

## Check before you use
Every result is a draft. Re-solve a few problems yourself, read the student pages, and adjust for your students. You make the final calls on groups, grades and accommodations.
