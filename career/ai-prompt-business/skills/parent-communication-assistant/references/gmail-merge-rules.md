# Gmail Mail-Merge Rules

Source: Google's Gmail Help page "Send personalized emails with mail merge" (support.google.com/mail/answer/12921167), read 2026-12-01 [SYNTHESIS PC rule 3; source 25]. Google updates that page without showing a date, so limits and menus may change. Tell teachers to check the page for the current clicks.

## Edition check (ask before giving merge steps)
- Mail merge is available on Education Standard and Education Plus, plus some business plans.
- **Education Fundamentals isn't on the eligible list.** If the teacher says Fundamentals or isn't sure, say so and suggest asking the technology department. Alternatives:
  1. a merge tool the district already approves (the teacher's technology department names it);
  2. one letter per family, copied by hand from a filled-in document;
  3. printed letters.

## Header and tag rules (the checker enforces these)
| Rule | Why |
|---|---|
| Tags use @ (for example @StudentFirstName), never {{ }} or << >> | With a linked spreadsheet, Gmail turns column headers into @tags. |
| Headers use letters and numbers only: `StudentFirstName`, `MissingWork1` | A header with special characters becomes a position tag such as @A. |
| Each header is unique | Two identical headers make the tag ambiguous (house rule). |
| Contacts are on the **first tab**, as plain text | Gmail reads the first tab only and expects text. No formulas in the merge tab. |
| An email column on the first tab | Gmail needs an address for each row. Addresses with special characters are invalid. |
| Every optional field has a default | A missing value stops the merge for that row unless a default is set, the value is filled, or the recipient is removed. |
| Link Drive files instead of attaching | Attachments are copied to every recipient (500 recipients × 10 MB ≈ 5 GB). |

## Standard headers
`Email` (required), `StudentFirstName`, `GuardianName`, `PreferredLanguage`, `ImproveThisWeek`, `MissingWork1`–`MissingWork3`, `PositiveNote`, `Assignment1Name`, `Assignment1Score` (up to 3), `OverallGrade`, `AsOfDate`, `TeacherNote`, `DriveLink`.
Converting from older templates: drop spaces and symbols ("Student First Name" → `StudentFirstName`, "Missing #1" → `MissingWork1`).

## Defaults table (always include)
| Tag | Required? | Default if blank |
|---|---|---|
| @GuardianName | No | Family |
| @StudentFirstName | Yes | – |
| @MissingWork1 | No | no missing work right now |
Required means the teacher fills every row. Optional means Gmail uses the default if the cell is blank.

## Limits and notices
- Up to **1,500 sends a day, counting regular email too**: once the teacher's regular and merge emails reach 1,500 that day, merge stops until the next day. School accounts have a 2,000-message total; the last 500 are for regular email. For more families, or on a heavy email day, split the sheet and send on different days. [Rechecked 2026-12-12]
- **No Cc or Bcc** when a spreadsheet is linked (with recipients typed in by hand, one Cc or Bcc is allowed and is copied on every email). Plain-text mode can't use merge.
- Gmail adds an **unsubscribe link** automatically. People in the school's own domain can't unsubscribe, but most parent emails are outside it, so families **can**. Families who unsubscribe won't get later merge messages, so required notices also need another channel (the school's messaging system, a printed letter or a phone call). [Applied from source 25]

## Merge steps for the teacher (Standard or Plus)
1. In the district's Google Sheets, make a new sheet. Paste the headers into row 1 of the **first tab**, then fill in your families from your own records. The data never goes into the AI chat.
2. Type grades as text (see `grade-display-rules.md`).
3. In Gmail, start a new message, turn on mail merge, and link the sheet. Google's help page shows the current clicks.
4. Paste the subject and letter. Check that each @tag shows up as a merge tag, and set the defaults from the table.
5. **Send a test to yourself first.** Read one filled-in message.
6. Send in batches by PreferredLanguage, with the right letter for each language (see `language-access.md`).

The assistant never sends, never says a message was sent, and never claims the sheet is "linked" unless the teacher says they did it.
