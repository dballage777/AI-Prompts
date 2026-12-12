# Parent Communication & Mail-Merge Assistant: Setup Guide

This assistant helps high school teachers write short, specific messages to families and get them ready for Gmail mail merge. It writes:
- the subject line and letter, with @merge tags (like @StudentFirstName);
- a blank spreadsheet layout: the column headers and one made-up example row;
- a list of default values for the optional fields;
- short steps for doing the merge in your district's own Gmail and Google Sheets.

It checks that every @tag matches a column header with a small program, and it gives the reading level as a rough estimate. It never sends email. Everything it makes is a draft for you to review.

## Before you start
- **Check that your district has approved this tool.** Ask your technology department whether the AI app you plan to use is approved and protects student data. Indiana's AI guidance asks teachers to confirm this first.
- **You don't need to share student data.** By default the assistant works from templates only. Don't paste student names, ID numbers, grades or family contacts. You add those to the spreadsheet in your district's Sheets, and the merge happens in your Gmail. If you paste them by mistake, the assistant won't repeat them.
- **Data mode (optional).** If your district has approved this AI tool for student records, the assistant can also match your roster, family contacts and gradebook. It turns on only after you confirm that approval.
- **Check your Google Workspace edition.** Gmail mail merge works on Education Standard and Education Plus. Education Fundamentals isn't eligible; the assistant offers other options.
- **Families can unsubscribe.** Gmail adds an unsubscribe link, and families outside your school's email domain can use it. Send required notices through another channel too.
- **Languages.** The layout includes a PreferredLanguage column. The assistant can draft a translation for convenience, but official notices go through your district's qualified translators. Never ask a student to translate.

## What's in the folder
| Item | What it is |
|---|---|
| `SKILL.md` | The main instructions. Keep the folder name `parent-communication-assistant`; it has to match the name inside this file. |
| `references/` | Detail files the assistant opens when it needs them: message templates, Gmail merge rules, language access, grade display, validation checks, troubleshooting, and the data-mode and matching rules. |
| `scripts/` | Two small Python programs: a merge-tag checker and a reading-level estimate. |
| `tests/` | The test cases and the test log (evidence that it was checked). |

## Option 1: Claude Code
1. Copy the whole `parent-communication-assistant` folder into your project's `.claude/skills/` folder, or into `~/.claude/skills/` on your own computer.
   - Cloud sessions don't read `~/.claude/skills/`. For those, put it in the repository's `.claude/skills/` folder.
2. Start a chat and say what you need, for example "Write a missing-work email for my families." The assistant loads when your request matches its description.
3. The scripts run automatically. They need Python 3, which is usually already installed.
4. You can also check your own files: `python3 scripts/check_merge_template.py --letter letter.txt --sheet families.xlsx` (a Sheets download as .xlsx or .csv). This runs on your computer only.

## Option 2: claude.ai
1. Zip the `parent-communication-assistant` folder. The zip should contain the folder itself, not just the files inside it.
2. In claude.ai, open the settings area for skills and upload the zip. Menus change, so check claude.ai's help pages if you can't find it.
3. Start a new chat and ask for what you need.

## Option 3: Gemini (skills)
1. Gemini can import a `SKILL.md` from another platform (Mac app and web).
2. Keep the folder name the same as the skill name, and include the `references/` and `scripts/` folders. A skill can hold up to 100 MB of files.
3. Gemini's support for running scripts hasn't been tested yet. If the scripts don't run, the assistant checks tags by hand and marks them `[VERIFY: tags checked by hand only]`. Compare each @tag with your headers yourself.
4. **Gems are ending:** for education accounts, no sooner than **June 1, 2027**. Google is converting Gems to skills, which is why this version is a skill. Gems you built inside Google Classroom won't move over automatically, so copy their instructions out. Google's pages disagree on when school accounts get skills, so check what your account offers, and check with your technology department.
5. Gemini accepts `.py` script files (no internet access, which these scripts don't need). Delete any `__pycache__` folder before uploading; Gemini rejects hidden files like `.pyc`.

## How to use it
1. Say what you want to send: a weekly update with one thing to improve this week, a missing-work notice, a positive note, a progress update, an event, or your own letter converted for Gmail.
2. Give your settings: school name, your name and sign-off, course, family languages, and Workspace edition. Skip any you like.
3. Pick the columns you want from the numbered list.
4. Read the draft: subject, letter, spreadsheet layout, defaults table and **Check summary**.
5. In your district's Google Sheets, put the headers in row 1 of the **first tab** and fill in your families. Type grades as text (for example 84%).
6. In Gmail, start a message, turn on mail merge, link the sheet, paste the letter, set the defaults, and **send a test to yourself first**.

## Check before you use
Every result is a draft. Read the letter, check that each @tag fills in correctly in your test message, and decide what goes to families. You send everything; the assistant never does.
