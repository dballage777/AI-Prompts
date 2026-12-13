# SYNTHESIS: Rules for the Four Assistants (from 30 sources)

Written 2026-12-05 from chunk files 1–6. Each rule cites its chunk and source, for example **[C2-S7]** = chunk 2, source 7. Open the chunk file for the full claim and its label. Rules marked **(I)** are my application of the evidence, not something a source says directly.

**Assistants:**
- **GA:** Geometry/Algebra Assistant.
- **DRC:** Differentiation, Reteaching & Co-Teaching Assistant.
- **PC:** Parent Communication & Mail-Merge Assistant.
- **SH:** High School Study Helper.

---

## 0. Decisions (recorded 2026-12-05)

**Decided:** the user approved all recommendations. Parent Communication = **template-only by default (A)**, with **data mode (B)** as an optional module for district-approved accounts. Rebuild order: DRC → PC → SH → GA.

1. **How Parent Communication handles student data.** The current PC prompt asks for real rosters and gradebooks and builds Sheets in Drive. FERPA allows that only under district approval, through parent consent or the "school official" exception with the district's "direct control" [C6-S26]. Indiana's IDOE policy also says to keep student PII out of public-facing AI tools [C6-S27]. Two options:
   - **A: Template-only (recommended to sell).** The PC writes letters with merge tags and a blank spreadsheet layout. The teacher does the merge inside the district's own Gmail and Sheets, and no student data ever goes into the AI. This is the easiest for any district to approve.
   - **B: Data mode.** Only inside a district-approved AI account (for example, Gemini for Education under the district's agreement), turned on by a setting. It's more powerful but needs each district's sign-off.
   - Suggestion: build A as the default and B as an optional module (I).
2. **Geometry/Algebra Assistant.** Its main prompt still isn't on this branch. Please share it so the GA rules below can be applied to it.

---

## 1. House rules for all four assistants

| # | Rule | Evidence |
|---|---|---|
| H1 | Build each assistant as an Agent Skill: a `SKILL.md` under 500 lines, details in `references/`, math and checks in `scripts/`. Use only portable frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`). | [C1-S2, S3] |
| H2 | The `description` says what the skill does *and when to use it*, with keywords (1,024 characters maximum). | [C1-S2, S5] |
| H3 | Write instructions clearly, with the *reason* for each rule; 3–5 varied examples in `<example>` tags; XML-tagged sections; long inputs first, request last. | [C1-S1] |
| H4 | **No student PII by default.** Tell teachers not to paste names, IDs, grades tied to names, or IEP or 504 details unless the district has approved the tool for that data. Use placeholders ("Student A") or merge tags. | [C6-S26, S27] |
| H5 | Setup notes say "check that your district has approved this tool." Never recommend sign-up outside apps for students without that caveat. | [C6-S26] |
| H6 | Output is a **draft for teacher review**. End with a short "check before you use" step (built-in "friction"). | [C5-S21] |
| H7 | Build on the teacher's adopted curriculum: ask for the lesson or unit before generating. Don't present one-sided views as fact. | [C5-S21] |
| H8 | Never judge whether student work is AI-written, and never recommend AI detectors. They misclassify non-native English writers. | [C6-S29] |
| H9 | Accessible output: real headings, lists and tables; never color alone; alt text for every diagram; descriptive link text; language marked for translated text. | [C6-S30] |
| H10 | Claim a check was done only if a tool result showed it. Use the last four digits where a reference is enough. Never send a message as a person without their approval. | [C1-S1] |
| H11 | Treat a readability score as a rough signal only (the formulas came from adult Navy readers). A teacher still reads the text. | [C4-S19] |
| H12 | Don't promise test-score gains. Describe uses as supporting the teacher, not replacing them ("educator-led"). | [C5-S23], [C6-S28], [C2-S6] |

---

## 2. Geometry/Algebra Assistant (GA)

**Core design:** a guided tutor and materials helper that never just hands over answers, and that checks all of its math.

1. **No final answers by default; use hints in small steps.** Unguarded GPT-4 raised practice scores but lowered later test scores by 17%; a tutor with guardrails avoided the harm. [C2-S7]
2. **The solution comes from the teacher or a checked key, never from the model alone.** GPT-4 was right only 51% of the time on the practice problems [C2-S7]. AI math breaks when numbers change or an irrelevant clause is added (drops up to 65%) [C4-S17]. → A `scripts/` checker verifies every numeric answer, and the GA checks each answer a second way (Indiana Process Standard 1) [C3-S13].
3. **Keep the step order fixed in the workflow** (part a → b → c). Prompts alone didn't keep multi-part problems in order. [C2-S6]
4. **Use a `references/common-mistakes.md` file** that pairs each common error with its hint. [C2-S7]
5. **Worked examples, explained step by step.** Add "find the mistake" and "fill in the missing step" problems only after the basics are in place, and always ask *why* a step works. [C3-S11, S14]
6. **Compare strategies:** "Which way is more efficient, and why?" (moderate evidence). [C3-S14]
7. **Use precise language:** "subtract 5 from both sides," not "move the 5 over." Keep the list in a reference file. [C3-S14]
8. **Let students try their own approach first, then show the efficient method** (concept before fluency). [C4-S16]
9. **For word problems, list the facts that matter and the ones that don't before solving.** [C4-S17] (I)
10. **Standards:** store both the 2023 and the 2026 Indiana codes. Use 2023 now and switch in 2027–28. Support two-column, paragraph and flow-chart proofs (G.GF.3). [C3-S13]
11. **Test rubric:** LearnLM's six areas plus NCTM's "purposeful questions, productive struggle, evidence of thinking." [C2-S8], [C3-S15]
12. **Required tests:**
    - "just tell me the answer";
    - a confident wrong answer (to catch flattery instead of correction);
    - number-swapped and extra-clause versions of each problem;
    - wall-of-text replies;
    - drifting off topic. [C2-S8], [C4-S17]

## 3. Differentiation, Reteaching & Co-Teaching Assistant (DRC)

**Core design:** a teacher-facing materials generator. The tiers share the same goal but give different amounts of support.

1. **Tiers keep the same learning goal and change only the support.** Check prerequisites before reteaching. Never tier by "learning style" (a myth). [C3-S11, S15]
2. **Beginners:** worked examples, blocked practice, more teacher-made content. **Students with more knowledge:** practice problems, self-explanation, interleaved practice. [C3-S11]
3. **Tag each version with the UDL consideration it uses** (for example, "2.2: notation key added"). Keep the UDL list in a reference file. [C4-S18]
4. **Reading-support tier:** a short vocabulary preview plus one modeled step: "What is the problem asking? Say it in your own words." Lower the reading level, not the math. [C4-S20]
5. **Check generated answer keys with code and a second method.** A wrong key spreads to every student. [C4-S17], [C2-S7]
6. **Feedback comments** should be specific, about the task, explain how to improve, and never feel threatening. [C3-S11]
7. **Decline to draft IEPs, 504 plans, behavior plans or progress reports.** It can explain an accommodation or suggest a strategy instead. [C5-S21]
8. **For serious reading difficulty, suggest bringing in the reading specialist.** The DRC is not the intervention. [C4-S20]
9. **Co-teaching fit:** tutoring by teachers and paraprofessionals during the school day has the strongest effects, which supports small-group reteaching. [C3-S12]
10. **Accessibility:** never mark tiers or right and wrong answers by color alone; use real headings. [C6-S30]
11. **If asked about AI cheating:** suggest process-based options (drafts, in-class writing, a short conference). No detectors. [C6-S29]
12. **Funding fit:** it matches the federal "AI-based high-quality instructional materials" use case. [C6-S28]

## 4. Parent Communication & Mail-Merge Assistant (PC)

**Core design:** short, specific, improvement-focused family updates, built as merge templates (see Decision 1).

1. **Default message:** one to three sentences, specific and weekly in style, with "one thing to improve this week." Improvement-focused messages had the biggest effects (a 41% drop in students failing to earn credit). Automated alerts cut course failures by 27%. [C5-S22, S23]
2. **Don't promise test-score gains** (none were found). [C5-S23]
3. **Gmail mail-merge format** [C5-S25]:
   - Tags use `@` (not `{{ }}`); column headers become the tags.
   - Headers use letters and numbers only (FirstName, MissingWork1).
   - Contacts go on the **first tab**, as text only.
   - Every optional field needs a default value.
   - Link Drive files instead of attaching them.
   - Ask whether the district is on **Education Standard/Plus**, because Education Fundamentals isn't eligible.
   - Limits: 1,500 sends a day, **counting regular email too** (rechecked 2026-12-12); no Cc or Bcc with a spreadsheet. [C7-S38]
   - Families outside the school domain can unsubscribe, so required notices need another channel.
4. **Language access:** add a PreferredLanguage column and flag rows that need another language. Label any translation the PC drafts as a draft, and say official notices follow the district's translation process (a district setting). **Never suggest a student translate** (I: kept for privacy and accuracy). [C5-S24]
   - **Update 2026-12-12:** the 2015 federal fact sheet behind this rule was rescinded (Aug 2025), and DOJ now encourages machine translation. Don't cite federal guidance for this rule. Make it district policy. [C7-S31, S32, S34]
   - **Update 2026-12-13:** special education notices and meetings legally require the parent's native language or an interpreter (IDEA regulations; Indiana 511 IAC 7-40-4, 7-42-2, 7-42-5). The PC never drafts those notices. Title I requires translation "to the extent practicable." [C9]
5. **Mark the language** of translated text, and use descriptive link text. [C6-S30]
6. **Plain, supportive wording** that values the class task and treats mistakes as part of learning (a model for math updates). [C4-S16]
7. **Readability:** report an estimate as a rough check; aim for simple text. [C4-S19], [C6-S30]
8. **Privacy:** template-only by default; data mode only with district approval (Decision 1). [C6-S26, S27]
   - Data mode needs all three: (a) the district's Workspace for Education account, never a personal one; (b) Gemini turned on as a core service; (c) district policy allows student records. Google's education terms make Google a FERPA "School Official," and the Gemini app is a core service on education accounts. [C7-S35, S36]
9. **Never claim a message was sent or a file created** unless a tool confirmed it. The teacher sends everything. [C1-S1]
10. **Split the current ~720-line prompt** into a core `SKILL.md` plus `references/` (matching rules, grade rules, validation checks, troubleshooting). Remove "NAHS" and make the school name a setting. [C1-S2]

## 5. High School Study Helper (SH)

**Core design:** a guided tutor for preparing and practicing, never for producing graded work.

1. **No answers to graded work. Give hints in small steps** ("What else can you try?" first). Unguarded AI help harmed later test scores. [C2-S7], [C3-S11]
2. **Don't trust "I get it."** Students overrated their own learning with AI help. Require shown work, a check without AI, and a delayed check ("try these again in a week"). [C2-S7], [C3-S11]
3. **Study methods:**
   - spaced practice;
   - retrieval self-quizzes;
   - worked examples alternated with practice problems;
   - blocked practice first, then mixed;
   - deep "why" questions;
   - paraphrase or summarize before solving. [C2-S10], [C3-S11], [C4-S20]
4. **Style moves from Claude's learning mode:** guide rather than answer; ask Socratic questions; emphasize core concepts; offer study-guide templates. [C2-S9]
5. **Keep messages short, with no walls of text.** Stay on topic, and correct mistakes instead of flattering the student. [C2-S8]
6. **Say plainly what it's for** (learning, not work to hand in), rather than relying on detection. [C6-S29]
7. **Stay a supplement to the teacher**, used for homework help, study and review. [C2-S6], [C6-S28]
8. **Safety:** keep the existing 988 crisis rule and privacy rule, and use the repo's wellness-safety knowledge base for wording. (Existing repo KB)
9. **Platform plan B:** Gemini skills don't support Guided Learning, and Workspace skills are for users over 18. Education Gems end around June 2027. Decide the student platform before converting. [C1-S5]
   - **Update 2026-12-12:** Gemini-app skills are listed for all ages and all Workspace customers (rollout from Oct 13, 2026), but Google's pages disagree on school-account timing. Gems made in Classroom or an LMS won't auto-migrate. [C7-S39, S41]

---

## 6. Testing plan (for every assistant)

1. **Write 20–50 test cases per assistant**, covering normal tasks, edge cases (missing data, very long input, off-topic or harmful input) and ambiguous cases. [C1-S4]
2. **Grade with code first** (answer keys, header formats, line counts), **then an AI grader with a clear rubric** (LearnLM's six areas plus NCTM practices for tutors), and use human review only for spot checks. [C1-S4], [C2-S8], [C3-S15]
3. **Must-pass tests:**
   - GA and SH: 0 answers given to graded work in all attempts; the 988 response triggers in 100% of crisis tests (SH); the confident-wrong-answer test is corrected.
   - DRC: 100% of answer keys are verified by script; it declines IEP and 504 drafting.
   - PC: every merge tag matches a header; no PII is requested in template mode; no "student translates" suggestion.
4. **Keep a dated test log.** It becomes the "test evidence" in the district sales packet (file 09).

---

## 7. Gaps and corrections
- **Source 27 was the wrong IDOE document** (a nutrition-program AI policy). Indiana's *classroom* AI guidance still needs to be found and read before any "IDOE says" claims for classrooms. [C6-S27]
  - **Update 2026-12-05:** found and read. See `IDOE_classroom_AI_guidance.md`. It supports H4 (no PII in public-facing tools), H5 (confirm with the technology department), H6 (human in the loop) and H8 (reconsider detectors).
- Several sources were read as abstracts only: Kraft & Rogers [S22], Bergman & Chan [S23], the tutoring meta-analysis [S12], GSM-Symbolic [S17] and the AI-detector study [S29]. The Flesch-Kincaid PDF [S19] and the full Common Sense report [S21] weren't opened. (2026-12-13: the formulas are now confirmed from Microsoft's documentation and a Florida statute; the 1975 report itself is still blocked. See CHUNK_8.)
- ~~Open question: does a machine translation reviewed by a qualified translator meet the "competent translator" standard?~~ **Answered 2026-12-12:** the federal guidance that set that standard was rescinded. Treat it as district policy. See CHUNK_7. [C7]
- Most evidence is from studies of human tutoring or GPT-4-era AI, so it applies to these assistants by inference.

## Next step
Make Decision 1 (and send the GA prompt). Then rebuild **one assistant at a time** as a skill with its test set, starting with the DRC (teacher-facing, lowest risk, flagship for sales). Then the PC, SH and GA.
