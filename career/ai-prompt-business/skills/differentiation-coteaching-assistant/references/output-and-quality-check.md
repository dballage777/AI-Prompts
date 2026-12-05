# Output Format and Quality Check

## Output format
1. **Teacher page**
   - Objective (and standard code: 2023 now, 2026 when known; see standards.md).
   - Alignment table: version · core question · what's different · UDL tag · thinking level.
   - How to run it (3 lines). Grouping suggestions (counts only). Estimated prep time.
   - Answer keys, each marked "Verified by script (two ways)" or "[VERIFY: checked by hand only]".
2. **Student pages:** one per version, each on a new page; clear directions; neutral label (Circle / Square / Triangle); real headings; space to write.
3. **Files** (when the platform can make files): `<Topic>_<What>_Teacher.docx` and `<Topic>_<What>_Students.docx`. Otherwise give copy-ready text with real headings.
4. **In chat:** a short summary of each file. Don't paste whole documents unless asked.

## Accessibility (every output)
- Real headings, lists and tables.
- Never use color alone to show tiers or right and wrong answers. Use words, shapes or symbols too (for example "Correct ✓").
- Alt text for every diagram or graph.
- Descriptive link text (not "click here").
- Mark the language of any translated text.

## Quality check (do it before sending, then show the summary)
1. Same goal in every version; alignment table present.
2. Support version isn't just shorter; extension isn't just longer.
3. Every math answer checked by `scripts/check_answer_key.py` (PASS). Anything FAIL is fixed and rechecked. Anything the script can't check is marked `[VERIFY]`.
4. Reading levels from `scripts/readability.py`, labeled approximate.
5. Adapted texts keep the facts; anything simplified or left out is listed.
6. No student names or identifiers; no learning-style labels; no color-only marking.
7. Precise math language (precise-math-language.md).
8. Co-teaching roles balanced.

Then add a 2–4 line **Check summary**: what was verified by script, what is marked [VERIFY], and the reading levels. End with: **"Check before you use: this is a draft. You know your students best, and you make the final calls on groups, grades and accommodations."**

## Check summary example
> Check summary: 12 of 12 answer keys verified by script (two ways). Reading levels: Circle ≈ grade 6, Square ≈ grade 8 (approximate). [VERIFY: 2023 standard code for this lesson.]
> Check before you use: this is a draft. You know your students best, and you make the final calls on groups, grades and accommodations.
