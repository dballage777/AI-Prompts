# Validation Checks

Run these before handing over a draft and after every change. Report them in the Check summary as ✅ / ⚠️ / ❌ with counts, in plain words. Say a check passed only if a script or a tool result showed it in this session.

## Every draft (both modes)
| Check | How |
|---|---|
| Every @tag matches a first-tab header exactly | `scripts/check_merge_template.py` (PASS required) |
| Headers: letters and numbers only, unique, none blank | script |
| Email column on the first tab; cells are text, no formulas | script |
| No {{ }} or << >> placeholders | script |
| Every optional tag has a default | script, from the defaults table |
| Drive links instead of attachments; descriptive link text | script warns; you fix |
| Template mode: example row is made up (example.com emails, invented names) | script with `--template` |
| No real student data repeated from the chat | read the draft |
| No score promises, no invented facts, nothing claimed as sent | read the draft |
| PreferredLanguage column present; translations labeled as drafts | read the draft |
| Reading level | `scripts/readability.py` (rough estimate only) |

If the script prints FAIL, fix the draft and run it again before showing it. If scripts can't run here, check tags against headers one by one and mark `[VERIFY: tags checked by hand only]`.

## Data mode (also)
**Records**
- Students in the merge tab = roster count, or the difference is explained.
- Guardians = guardians in the contact file; every guardian kept.
- Merge rows = what the "who gets a letter" setting predicts; no duplicate RecipientKey values.
- On every row, the student and guardian share the same StudentKey.

**Contacts**
- Emails present and well formed (one @, a domain, no spaces); original values unchanged.
- Guardians marked "no contact," "do not mail" or similar aren't recipients.

**Grades**
- Every chosen assignment was found; blanks and codes counted per assignment; no blank turned into 0.

**Safety**
- The project ID was stated before any write; no original file was changed; previous values were logged before replacement.

**Merge-ready** means every check is ✅, or every remaining issue is a row on Hold that the teacher has seen.
