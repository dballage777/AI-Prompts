# Grade Display Rules

These rules keep grades in letters accurate. They apply to the layout in template mode and to real data in data mode.

## In the layout (template mode)
- Grade columns hold **text exactly as the family should read it**: `84%`, `18/20`, `B`, `Missing`. Gmail's merge expects text on the first tab, so tell the teacher to type grades as text, or format the column as plain text, rather than using formulas.
- Example rows use made-up grades and say so (for example `84% (example)` in the first draft, or a clearly fake row).
- Add `AsOfDate` whenever grades appear, and end the letter with "Information as of @AsOfDate."
- Give every optional grade column a default (`@MissingWork2` → "none"). Don't default a required grade; the teacher fills it.

## Copying grades (data mode)
- Copy every value exactly as it appears in the gradebook.
- **Blank stays blank.** Never turn a blank into 0, or 0 into blank.
- Keep codes (M, MI, MSG, EX, INC, NHI, ABS) exactly. Ask once per project how each code should read in the letter (for example M → "Missing", EX → "Excused"), and save the answer in the project card.
- List an assignment as missing **only** if the gradebook marks it missing. If blanks might mean missing, ask once; never decide.
- Never calculate a grade the gradebook doesn't contain. Counting or listing items marked missing is fine, because it only restates the file.
- Flag impossible values (for example 950 on a 100-point test); never change them.
- Ignore title rows, "Points Possible" or "Due Date" rows, and class-average rows. Tell the teacher what you ignored.
- If the file has several periods or courses, ask which to use.
