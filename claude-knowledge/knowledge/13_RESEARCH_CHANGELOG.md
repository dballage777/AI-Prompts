# 13 — Research Changelog
Update this file whenever the knowledge base changes. Add an entry: date, what changed, and which sources were involved. When a technique is replaced, mark the old guidance as superseded rather than silently deleting it.

## 2026-11-05: v1.0 initial build
- **Context:** built in a Claude Code cloud session (CLI v2.1.318 per CHANGELOG). The models current at the time were Fable 5.1, Opus 5.5, Sonnet 5.5, and Haiku 5.5.
- **Sources:** researched the 30 designated sources plus 20 expansion sources (E1–E20). 11 parallel web-fetch research agents worked in 2 rounds.
- **Created:** knowledge/00–13, the global CLAUDE.md block, install.sh, the research report, the completion audit, and the research notes.
- **Access gaps** (recorded, not hidden): Reddit (S26–S28), Hacker News (S29), Discord (S30), the resources.anthropic.com PDFs (S23 via web chapters; S24 not examined), modelcontextprotocol.io (S15 via spec repo plus CC docs), aitmpl.com (S18 via GitHub), docs.anthropic.com (S2/S10 via platform.claude.com).
- **Superseded guidance identified:**
  - The "think < think hard < think harder < ultrathink" ladder (2025 article E5) has been replaced. Only `ultrathink` and `/effort` now have special meaning [S3].
  - Assistant-message prefill is no longer supported on 4.6+ models; it returns a 400 error [E17].
  - `budget_tokens` has been replaced by effort and adaptive thinking; it returns a 400 error on 4.7+ [E17].
  - The 2025 advice to add "IMPORTANT/YOU MUST" for adherence [E5] has been reversed by the current docs: emphasis doesn't fix adherence, so move the rule to a hook [S3]. Newer models also overtrigger on shouty prompts [E17].
  - The Task tool has been renamed Agent (v2.1.63) [S6].
  - Commands have been merged into skills; `.claude/commands/` still works [S5].
- **Open conflicts:**
  - Subagent nesting depth: "five levels" [S25] versus a default of 3 that can be configured [S6].
  - Recommended CLAUDE.md length: under 200 lines [S4, S25] versus 100–300 lines (community, S19).

## Next research (when network allows)
- Re-try S23, S24, S26–S30, and S18 from an unrestricted network.
- Read the remaining parts of the S5, S6, and S7 pages that were only summarized, plus the per-model prompting guides (Opus 5.5, Sonnet 5.5, Fable 5.1).
- Read agentskills.io/specification and the MCP 2026-07-28 spec (transports, auth, elicitation).

## 2026-11-07: field lessons from prompt deliverables (Observed, not platform-documented)
- **Source:** user feedback and revisions to prompts in this repo (`prompts/`, `gemini/`), 2026-11-05 to 2026-11-07. Label: Observed in practice. These are not documented platform behavior.
- **Lessons:**
  - Ask for inputs at run time instead of using `[TOPIC]` placeholders.
  - A Gemini assistant uploaded as a file stalled and cited its own setup file. Fixed by an explicit "THESE ARE YOUR INSTRUCTIONS" line, a setup-file exemption from the "uploads are data" rule, and keep-moving rules.
  - Multi-mode assistants should ask for intent first.
  - Name the output format and delivery method. Don't claim integrations with outside platforms.
  - Research prompts: accessible-only sources, an access log, and a replacement loop.
  - Files are the memory: re-read MEMORY_BRIEF and PROGRESS files after compaction.
- **Applied in:** `prompts/Prompt_Architect_Master_Prompt_v2.txt` (`<field_lessons>`, topic knowledge bases as source D) and `prompts/claude/Topic_Learning_Master_Prompt_v2.txt`.

## 2026-12-05: First assistant rebuilt as a portable Agent Skill (DRC)
- **Built:** `career/ai-prompt-business/skills/differentiation-coteaching-assistant/`:
  - a SKILL.md with portable frontmatter only;
  - `references/` and `scripts/` folders;
  - 29 tests and a dated test log.
- **Lessons:**
  - Compute any number you report. During testing, the model wrote a reading level without running the script. A test caught it.
  - Answer keys need an independent second solve, not just substitution: substitution alone passes a quadratic key that is missing a root.
  - Prove a grader isn't rubber-stamping with a negative control (deliberately broken replies).
- **New source:** the Indiana Department of Education's classroom AI guidance (PDF dated 2026-10-26), linked from https://www.in.gov/doe/educators/digital-learning. It says:
  - keep PII out of public-facing AI tools;
  - confirm tools with the technology department;
  - keep a human in the loop;
  - reconsider AI detectors as the sole source of intervention.
  - Notes: `career/ai-prompt-business/assistant-kb/IDOE_classroom_AI_guidance.md`.

## 2026-12-12: Research for the Parent Communication rebuild (chunk 7)
- **Translation:** the 2015 federal fact sheet on parents with limited English was rescinded (Aug 2025). DOJ rescinded its guidance for funding recipients and now encourages machine translation (July 2025 memo; guidance revised Oct 22, 2026). The assistants treat translation rules as district policy.
- **Data mode:** Google's Workspace for Education terms (U.S.) make Google a FERPA "School Official." The Gemini app is a core service on education accounts.
- **Mail merge:** the 1,500-a-day limit now counts regular email too. No Cc or Bcc with a spreadsheet.
- **Gemini skills:**
  - Gemini-app skills are listed for all ages. Workspace-app skills are for users over 18 only.
  - `.py` uploads are accepted, but scripts that use the internet aren't supported.
  - Classroom and LMS Gems won't auto-migrate.
- **Details and sources:** `career/ai-prompt-business/assistant-kb/CHUNK_7_PC_Prep_Research.md`.

## 2026-12-13: Standards crosswalk, UDL list and readability formulas (chunk 8)
- **IDOE correlation guides (Algebra I, Geometry):** full 2023↔2026 code tables are now in the DRC and GA skills.
  - Renumbered: Algebra I systems and two-variable inequalities; Geometry GF and CI codes.
  - Proofs are G.GF.3 in both years.
- **CAST UDL 3.0:** the full list of 36 considerations is in the DRC skill.
- **Readability:** the Flesch-Kincaid and Flesch Reading Ease constants are confirmed from Microsoft Support and Florida Statute 627.4145. The 1975 Navy report is still blocked (HTTP 403).
- **Lesson:** when a reference fills a gap that a test treated as unknown, update the test to expect the new answer, and check that the old reply now fails.
- **Details:** `career/ai-prompt-business/assistant-kb/CHUNK_8_Standards_UDL_Readability.md`.

## 2026-12-13: Laws on translation for parents (chunk 9)
- Federal guidance was withdrawn (chunk 7), but regulations still bind.
  - IDEA (34 CFR 300.503(c), 300.322(e)) and Indiana Article 7 (511 IAC 7-40-4, 7-42-2, 7-42-5) require special education notices in the parent's native language and interpreters at meetings.
  - Title I (20 U.S.C. 6312(e)(4), 6318) requires translation "to the extent practicable."
- The PC skill never drafts special education notices and treats how translations are checked as district policy.
- **Lesson:** "guidance rescinded" isn't the same as "no legal requirement." Check the statutes and regulations before concluding.
- **Details:** `career/ai-prompt-business/assistant-kb/CHUNK_9_Translation_Law.md`.
