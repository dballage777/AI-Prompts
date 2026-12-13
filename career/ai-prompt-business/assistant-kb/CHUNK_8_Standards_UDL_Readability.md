# Assistant Knowledge Base: Chunk 8 (standards crosswalk, UDL list, readability formulas)

Read 2026-12-13. These fill the `[VERIFY]` gaps found while building the skills. **Labels:** D = documented in the source; I = my reading.

## Sources
- S42: IDOE, "2026–2023 Indiana Academic Standards Correlation Guide: Algebra I" (7 pages; PDF created 2026-11-09): https://www.in.gov/doe/students/indiana-academic-standards/files/2026-2023-ias-correlation-guide-mathematics-algebraI.pdf. Full text read.
- S43: IDOE, "2026–2023 Indiana Academic Standards Correlation Guide: Geometry" (6 pages): https://www.in.gov/doe/students/indiana-academic-standards/files/2026-2023-ias-correlation-guide-mathematics-geometry.pdf. Full text read. (Page 5's footer says "Algebra II"; the content is Geometry.)
- S44: CAST, *UDL Guidelines 3.0*, home page: https://udlguidelines.cast.org/. Read the full list of guidelines and considerations.
- S45: Microsoft Support, "Get your document's readability and level statistics": https://support.microsoft.com/en-us/office/get-your-document-s-readability-and-level-statistics-85b4969e-e80a-4777-8dd3-f7fc3c8b3fd2.
- S46: Florida Statutes (2026), §627.4145 "Readable language in insurance policies": https://m.flsenate.gov/Statutes/627.4145.
- Blocked: the 1975 Kincaid et al. Navy report (DTIC and the UCF repository both returned HTTP 403).

## Findings
1. **Crosswalk.** Both guides confirm that 2026 standards are "effective starting the 2027-2028 school year" and that "some standards have been renumbered." [S42, S43] D
   - **Algebra I:** most codes are unchanged. Renumbered: 2023 AI.SEI.1 → 2026 AI.L.5; AI.SEI.2 → AI.SEI.1; AI.SEI.3 → AI.SEI.2. 2026 AI.L.3 (forms of a line) and 2023 AI.L.3 (real-world linear modeling) have no partner codes. [S42] D
   - **Geometry:** 2023 G.GF.5 (slopes of parallel and perpendicular lines) has no 2026 partner, so G.GF.6 → G.GF.5 and G.GF.7 → G.GF.6. 2023 G.CI.1 (circle vocabulary) has no 2026 partner, so G.CI.2 → G.CI.1 and G.CI.3 → G.CI.2. 2026 G.CI.3 (circle relationships, including the equation of a circle) is new. 2023 G.TS.5 (design problems) has no 2026 partner. **Proofs are G.GF.3 in both.** [S43] D
   - Full table: `../skills/differentiation-coteaching-assistant/references/standards.md`. The same table is in the GA skill.
2. **UDL 3.0** has 9 guidelines and 36 considerations (list in the DRC skill's `references/udl-considerations.md`). The site still offers Guidelines 2.2, which use different numbering. [S44] D
3. **Readability formulas.**
   - Microsoft gives the grade level as "(.39 x ASL) + (11.8 x ASW) – 15.59" and reading ease as "206.835 – (1.015 x ASL) – (84.6 x ASW)." [S45] D
   - Florida's 2026 statute gives the same reading-ease constants, and counts "a contraction, hyphenated word, or numerals and letters, when separated by spaces" as one word. [S46] D
   - The skills' scripts use exactly these constants. That confirms the formula is correct; it doesn't confirm the scores are valid for teenagers. The adult-reader caveat [C4-S19] stands. I

## Applied
- DRC and GA `references/standards.md`: crosswalk table replaces the `[VERIFY]` row.
- DRC `udl-considerations.md`: full list.
- DRC and PC `scripts/readability.py`: source note.
- Test cases DRC E06 and GA E03 updated: they now expect the stored code instead of "I don't know."
