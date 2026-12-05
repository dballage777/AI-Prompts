# Matching Students and Guardians (data mode only)

These rules apply only in data mode. Template mode never sees a roster.

## StudentKey (IDs optional)
- Student IDs are **not required**. A roster with names and family emails is enough. Never refuse, stall or keep asking for IDs. Mention once, gently, that IDs make later matching faster.
- StudentKey = the student ID if the file has one; otherwise S001, S002… in roster order. Record which in the project card.
- In chat, show initials plus the last four digits of the key ("J.S. (…4521)" or "J.S. (S014)").

## ID matching (when both files have IDs)
- Find the ID column yourself (Student ID, Student Number, SIS ID, Local ID…). Ask only if two are equally likely (for example state ID vs. local ID).
- Treat IDs as text. Compare after removing spaces and a trailing ".0" left by spreadsheet exports.
- Leading zeros ("004521" vs. "4521"): point it out once and ask whether they're the same. Record the answer.
- Same ID with a clearly different name → **ID/name conflict.** Don't match; ask.
- Same ID twice in one file for different students → **duplicate ID.** Don't pick one; ask.

## Name matching (when a file has no IDs)
- **Confident match (used automatically):** first and last names agree exactly (ignoring capitals, extra spaces and "Last, First" vs. "First Last"), the full name appears only once in each file, and period, course or grade agree when both files have them.
- **Needs the teacher's OK (not used until confirmed):** repeated names; close but not exact names (nicknames, hyphens, accents, typos, middle names or initials); extra details that disagree.
- Never match automatically on similar spellings, nicknames or partial names. You may suggest ("Possible match: 'Jon S.' ↔ 'Jonathan S.', Period 3: same student?"), but leave them unmatched until confirmed.
- With the same or very similar names, show the records side by side (initials, key, period, family email domain) and require an ID or the teacher's choice.
- Report how many students were matched by name.

## Guardians
- Contact files list guardians across columns (Guardian1Email, Guardian2Email…) or one per row. Convert to one row per guardian, numbered G1, G2, G3 in the order given.
- **Keep every guardian.** Never choose one without asking.
- A guardian marked "no contact," "do not mail," "no educational rights" or similar is never a recipient. List them on Exceptions so the teacher is aware.
- Several emails in one cell ("a@x.com; b@y.com"): flag it and ask whether they're separate recipients. Don't split without approval.
- The same email for two guardians or for siblings is usually fine; note it (siblings get separate letters).

## Nothing is discarded
| Situation | What happens |
|---|---|
| Student with no guardian | Kept; `Hold - no family contact` |
| Guardian with no email | Kept; `Hold - no email` (still fine for printed letters) |
| Contact whose student isn't on the roster | Kept on Exceptions ("Not on roster"); ask whether to ignore |
| Gradebook student not in the project | Exceptions ("possibly new student"); offer to add (needs contacts and approval) |
| Project student not in the gradebook | Kept; grade columns blank; `Hold - no grade data`; ask whether to leave them out this time |
