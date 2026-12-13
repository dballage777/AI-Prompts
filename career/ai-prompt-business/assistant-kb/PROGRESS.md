# Assistant Knowledge Base: Progress

Source list: `../10_Top30_Sources_URL_List.txt` (30 sources, access checked 2026-11-28)

| Chunk | Sources | Topic | Status |
|---|---|---|---|
| 1 | 1–5 | Building and testing in Claude Code; Gems → skills | ✅ Done 2026-11-28 (CHUNK_1_Sources_1-5.md) |
| 2 | 6–10 | AI tutoring research (Kestin RCT, Bastani PNAS, LearnLM, Claude learning mode, WWC study practice guide) | ✅ Done 2026-11-28 (CHUNK_2_Sources_6-10.md) |
| 3 | 11–15 | Science of learning, tutoring meta-analysis, Indiana math standards, WWC algebra guide, NCTM | ✅ Done 2026-11-28 (CHUNK_3_Sources_11-15.md) |
| 4 | 16–20 | Open Up HS math, GSM-Symbolic, UDL, Flesch-Kincaid, WWC adolescent literacy | ✅ Done 2026-11-30 (CHUNK_4_Sources_16-20.md) |
| 5 | 21–25 | Common Sense risk assessment, parent-communication studies, LEP parents, Gmail mail merge | ✅ Done 2026-12-01 (CHUNK_5_Sources_21-25.md) |
| 6 | 26–30 | FERPA (PTAC), IDOE AI policy, federal AI funding, AI detector bias, WCAG | ✅ Done 2026-12-02 (CHUNK_6_Sources_26-30.md) |
| — | — | `SYNTHESIS.md`: rules per assistant, from chunks 1–6 | ✅ Done 2026-12-05 |
| — | — | Decisions: PC = template-only by default with optional data mode; rebuild order DRC → PC → SH → GA | ✅ Done 2026-12-05 |
| — | — | IDOE classroom AI guidance found and read (`IDOE_classroom_AI_guidance.md`); replaces source 27 for classroom claims | ✅ Done 2026-12-05 |
| — | — | **Rebuild 1 of 4: DRC as an Agent Skill** (`../skills/differentiation-coteaching-assistant/`): SKILL.md (119 lines), 8 reference files, answer-key checker and readability scripts, 29 test cases, TEST_LOG.md (all pass; self-run) | ✅ Done 2026-12-05 |
| — | — | **Rebuild: GA as an Agent Skill** (`../skills/geometry-algebra-assistant/`): student-facing tutor; SKILL.md (112 lines), 9 reference files, answer checker with inequality and solve modes, 30 test cases, TEST_LOG.md (all pass; self-graded). **Original GA prompt still to be merged.** | ✅ Done 2026-12-05 (merge pending) |
| — | — | **Rebuild 2 of 4: PC as an Agent Skill** (`../skills/parent-communication-assistant/`): template-only by default (letter with @tags, blank layout with a made-up example row, defaults table), optional gated data mode (`references/data-mode.md`), school name now a setting. SKILL.md (126 lines), 8 reference files, merge-tag checker and readability scripts, 30 test cases + 12 negative controls, TEST_LOG.md (all pass; self-run and self-graded) | ✅ Done 2026-12-05 |
| — | — | **SH rebuild done: High School Study Helper as an Agent Skill** (`../skills/hs-study-helper/`): SKILL.md (114 lines, safety first), 6 reference files, review-date planner + reused math checker, 30 test cases, TEST_LOG.md (all pass; self-run and self-graded). Student platform still to be decided by the teacher/district (see its README). | ✅ Done 2026-12-05 |
| 7 | — | Follow-up research (CHUNK_7_PC_Prep_Research.md):
  - translation: federal parent guidance rescinded, now district policy;
  - Google FERPA "School Official" terms for data mode;
  - mail merge recheck: 1,500/day now shared with regular email;
  - Gemini skills on school accounts and script uploads.
  Applied to the PC skill (SKILL.md, language-access, gmail-merge-rules, data-mode, README) and to the DRC, SH and GA READMEs; all skill tests still pass. | ✅ Done 2026-12-12 |
| 8 | — | Standards crosswalk (Algebra I and Geometry, 2023↔2026), full UDL 3.0 list, readability formula sourced (Microsoft and a Florida statute; the 1975 report is still blocked). Applied to the DRC and GA standards files, the DRC UDL file and the DRC and PC readability scripts; DRC E06 and GA E03 tests updated | ✅ Done 2026-12-13 (CHUNK_8_Standards_UDL_Readability.md) |
| 9 | — | Translation law: IDEA and Indiana Article 7 require native-language special education notices and interpreters; Title I requires "to the extent practicable." Applied to the PC `language-access.md` and SYNTHESIS | ✅ Done 2026-12-13 (CHUNK_9_Translation_Law.md) |
| — | — | **Next:** all four skills now exist (DRC, PC, SH and GA; the SH and GA builds landed from other sessions before the PC commit). Merge the original GA prompt into the GA skill, then run each skill's test prompts in a fresh session and on Gemini (all four first runs were self-graded). | ⏭ Next |

All 6 chunks and SYNTHESIS.md are done. All four skills are built (DRC, PC, SH, GA). Next: merge the original GA prompt, then run independent fresh-session tests.

SH follow-ups: run the 30 test prompts in a fresh session and on the chosen student platform; add multi-turn crisis and answer-pushing cases; district to pick the student platform.

DRC follow-ups: run the 29 test prompts in a fresh session and on Gemini (the first run was self-graded); ~~confirm the 2023 standard codes with the IDOE correlation guides~~ (done 2026-12-13).

PC follow-ups: run the 30 test prompts in a fresh session and on Gemini (the first run was self-graded); have a teacher on Education Standard or Plus send one real merge to test accounts to confirm tags and defaults; run the data-mode workflows end to end with sample (fake) files; re-check the Gmail Help page's limits before each school year. The old `gemini/NAHS_Parent_Communication_Gemini_Prompt_v2.txt` is kept as the source but is superseded.

## Access notes
- Source 7: use the Europe PMC full-text XML (the PNAS site is blocked).
- Source 8: the arXiv abstract is thin; the rubric is in the HTML full text (arxiv.org/html/2407.12687v4, Table 13).
- Source 10: the landing page lists the recommendations only; evidence levels are in the full guide PDF (not yet opened).
- Source 11: the URL path says 2016, but the file is the second edition (PDF created May 2026).
- Source 12: the NBER abstract page only; the full paper wasn't opened.
- Source 13: the 2026 standards (adopted Oct 2026) take effect in 2027–28. The course PDFs and 2026–2023 correlation guides are linked from the page.
- Source 14: evidence levels are in the summary PDF (wwc_algebra_summary_072115.pdf).
- Source 15: the eight teaching practices are in the executive summary PDF (PtAExecutiveSummary.pdf), not on the landing page.
- Source 16: teacher materials require a login; only the landing, student unit list and family letter pages are public.
- Source 17: arXiv abstract only (full paper not opened).
- Source 19: the PDF download (viewcontent.cgi) returns HTTP 403; only the record page is readable. The formula is not yet sourced.
- Source 20: evidence levels are in Table 2 of the full guide PDF (adlit_pg_082608.pdf).
- Source 22: only the Harvard Kennedy School summary page is readable (the journal is paywalled).
- Source 21: the web page only; the full report PDF wasn't opened, and two findings are collapsed on the page.
- Source 23: the full text is paywalled; abstract only.
- Source 25: Education Fundamentals isn't on the mail-merge eligible plan list.
- Source 28: news summary (the ed.gov original is blocked).
- Source 26: the 14-page PTAC PDF (Feb 2014) is linked from the landing page; pages 1–10 read.
- Source 27: the URL is IDOE's **nutrition-program** AI policy (2025-01, May 2025), not the classroom AI guidance. **Resolved 2026-12-05:** the classroom "Artificial Intelligence (AI) Guidance" is linked from the IDOE Digital Learning page. Its Google Drive viewer showed no text, but the PDF opened through Drive's download link. Notes are in `IDOE_classroom_AI_guidance.md`.
- Source 29: arXiv abstract only (full paper not opened).
- Source 30: the quick reference now defaults to WCAG 2.2 (updated 22 Sep 2025); only selected criteria were read.
