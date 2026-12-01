# Assistant Knowledge Base: Chunk 5 (Sources 21–25: AI teacher-assistant risk, parent-communication studies, LEP parents, Gmail mail merge)

Read 2026-12-01. I opened every page in this chat and read the sections relevant to the four assistants:
- **#21:** the Common Sense Media (Youth AI Safety Institute) "AI Teacher Assistants" risk assessment web page (updated Aug 6, 2025). I didn't open the full-report PDF. Two findings ("Frictionless design enables 'outsourced thinking'" and "High-stakes tools miss the mark") are collapsed on the page and showed only their headings, so I report only the headings plus the matching recommendation text.
- **#22:** the Harvard Kennedy School summary page for Kraft & Rogers (working paper RWP14-049). Abstract only; I didn't open the paper.
- **#23:** the Journal of Human Resources article page for Bergman & Chan (2021). **The full text is paywalled**, so I read the abstract and page metadata only.
- **#24:** the U.S. DOJ/ED Office for Civil Rights fact sheet on Limited English Proficient (LEP) parents (2 pages, full text).
- **#25:** the Gmail Help page "Send personalized emails with mail merge" (full page).

Every claim below comes from a page I opened.

**Labels:**
- **D:** Documented (official agency or organization page).
- **R:** Research (a peer-reviewed study, research synthesis or research preprint).
- **I:** Inferred (how I'm applying the source to your four assistants).

**Assistants:**
- **GA:** Geometry/Algebra Assistant.
- **DRC:** Differentiation, Reteaching & Co-Teaching Assistant.
- **PC:** Parent Communication & Mail-Merge Assistant.
- **SH:** High School Study Helper.

---

## Key takeaways for the four assistants

1. **Teacher-facing AI tools are rated "Moderate risk" overall; they work best when built on the teacher's existing curriculum and reviewed before use.** [S21] D
   - Principle ratings: Keep Kids & Teens Safe (low), Be Effective (moderate), Prioritize Fairness (moderate), Put People First (moderate), Be Trustworthy (moderate), Use Data Responsibly (low), Be Transparent & Accountable (low), Support Human Connection (minimal).
   - "AI teacher assistants work best when they build on existing high-quality curricula and materials—not replace them. Start with what you have."
   - Without integration they "risk fragmenting learning and undermining the coherent, sequential progressions that research-backed materials provide."
   - They can act as "invisible influencers," presenting "single-sided viewpoints as fact."
   - They need experienced educators to supply context and evaluate output; novice teachers "may lack the pedagogical critical thinking skills" to do so.
   - **The DRC and GA should ask the teacher to paste or upload the adopted lesson or unit (for example, the Open Up lesson from chunk 4) before generating, and should label output as a draft for teacher review.** I
2. **Keep the DRC away from drafting IEPs, 504 plans, behavior plans and progress reports.** [S21] D
   - Common Sense: "Avoid using AI to generate IEPs, 504 plans, behavioral intervention plans, or progress reports," because these "require synthesizing information from multiple sources over long time periods"; if used, "apply extra professional judgment and scrutiny."
   - It also recommends building in "friction": "key points for educators to pause and evaluate outputs."
   - **The DRC should decline to write these documents (it can explain an accommodation or suggest a classroom strategy), and every assistant should end with a short "check before you use" step.** I
3. **Short, frequent, specific messages to parents improve course completion; improvement-focused messages worked best.** [S22, S23] R
   - Kraft & Rogers: weekly one-sentence individualized teacher-to-parent messages in a high school credit-recovery program cut the share of students failing to earn credit from 15.8% to 9.3% (a 41% reduction), mainly by preventing drop-outs. Messages about "what students could improve" produced the largest effects. [S22] R
   - Bergman & Chan: weekly automated alerts about missed assignments, grades and absences cut course failures by 27% and raised class attendance by 12%, with no impact on state test scores. Effects were larger for below-median-GPA students and high school students. More than 32,000 texts cost $63 in variable cost. [S23] R
   - **The PC should default to short (one to three sentence), specific, weekly-style updates built from merge fields (missing work, grade, absences), and should offer a "one thing to improve this week" version, not only praise.** I
   - **Don't promise test-score gains in parent-facing text: S23 found none.** I
4. **Parents with limited English must get school information in a language they understand, from competent translators.** [S24] D
   - Schools must communicate with LEP parents about any program, service or activity communicated to English-proficient parents, including report cards, discipline, special education, parent-teacher conferences and permission requests.
   - Schools "may not rely on or ask students, siblings, friends, or untrained school staff to translate or interpret." Being bilingual alone is "not sufficient."
   - Parents can be LEP even if their child is proficient in English, and schools must respond to a parent's request for language assistance.
   - **The PC should add a "preferred language" column to its merge template and flag rows needing another language. It may draft a translation for convenience, but it must tell the teacher to route official notices (report cards, discipline, special education) through the district's competent translation or interpretation service, and must never suggest a student translate.** I
   - Whether a machine translation reviewed by a qualified translator meets the "competent" standard isn't addressed by this 2015 fact sheet. Open question. I
5. **Gmail mail merge has specific rules the PC's output must fit.** [S25] D
   - Eligible plans: Workspace Individual, Business Standard/Plus, Enterprise Standard/Plus, Education Standard and Education Plus.
   - Merge tags use "@" (for example @firstname); with a linked spreadsheet, the column headers become the tags. Contacts must be on the **first tab** and contain text only. A header with special characters becomes a positional tag (first column = "@A"). Email addresses with special characters are invalid.
   - A missing value for a tag causes an error; you can set a default (e.g., "Hi friend"), fill the value, or remove the recipient.
   - Up to 1,500 mail-merge recipients per day (work/school accounts have a 2,000 total daily limit). With a spreadsheet, no Cc/Bcc is allowed. Plain-text mode can't use merge. An unsubscribe link is added automatically; recipients can't unsubscribe from senders within their own organization.
   - Attachments are copied to every recipient (500 × 10 MB ≈ 5 GB); the page recommends linking a Drive file instead.
   - **The PC should: (a) produce column headers with letters and numbers only (e.g., FirstName, MissingWork1), on the first tab; (b) give a default for every optional field; (c) tell teachers to link files from Drive rather than attach; (d) ask whether the district is on Education Standard/Plus before giving mail-merge steps, since Education Fundamentals isn't on the eligible list.** I
   - **Parent emails usually go outside the school domain, so families can unsubscribe. The PC should note that unsubscribed families won't get later mail-merge messages and need another channel for required notices.** I

## Limits of this evidence
- S21's page summarizes a longer PDF I didn't open; two findings were collapsed. [S21] D
- S22 is a 2014 working paper; I read the abstract only. [S22] R
- S23's full text was paywalled; I read the abstract only, so I can't report the study's sample, location or messaging details. [S23] R
- Neither S22 nor S23 tested AI-written messages. Applying them to the PC is inference. I
- S24 dates from January 2015 (per its file name) and predates AI translation tools. [S24] D
- S25 is a help page that Google updates without a visible date; limits may change. [S25] D

## Claims table

| # | Claim | Source | Label |
|---|---|---|---|
| C47 | Common Sense rates AI teacher assistants "Moderate risk" overall (updated Aug 6, 2025), with ratings per eight AI Principles | S21 | D |
| C48 | AI teacher assistants work best building on existing high-quality curricula; without integration they risk fragmenting coherent progressions | S21 | D |
| C49 | AI teacher assistants can be "invisible influencers," presenting single-sided viewpoints as fact; output must be reviewed for accuracy, bias and appropriateness | S21 | D |
| C50 | Common Sense recommends avoiding AI-generated IEPs, 504 plans, behavioral intervention plans and progress reports, and building in "friction" points for review | S21 | D |
| C51 | Novice teachers may lack the skills to evaluate AI teacher-assistant output; Common Sense recommends extra oversight | S21 | D |
| C52 | Weekly one-sentence teacher-to-parent messages cut credit-recovery non-completion from 15.8% to 9.3% (41%); improvement-focused messages had the largest effects | S22 | R |
| C53 | Weekly automated alerts on missed assignments, grades and absences cut course failures 27% and raised attendance 12%, with no state test score impact; larger effects for below-median-GPA and HS students | S23 | R |
| C54 | Schools must communicate with LEP parents in a language they understand about anything communicated to English-proficient parents | S24 | D |
| C55 | Schools may not use students, siblings, friends or untrained staff as interpreters; bilingual staff aren't automatically competent translators | S24 | D |
| C56 | Gmail mail merge requires an eligible Workspace plan (Education Standard or Plus on the education side); tags use "@"; spreadsheet headers become tags; data must be on the first tab, text only | S25 | D |
| C57 | Gmail mail merge: missing tag values cause an error (default value allowed); 1,500 merge recipients per day; no Cc/Bcc with a spreadsheet; no plain-text mode; auto unsubscribe link; attachments copied per recipient | S25 | D |

## Sources
- S21: Common Sense Media Youth AI Safety Institute, "AI Teacher Assistants" risk assessment, updated August 6, 2025: https://institute.commonsensemedia.org/risk-assessments/ai-teacher-assistants. Read 2026-12-01 (web page only; full PDF not opened).
- S22: Kraft, M. A., & Rogers, T., "The Underutilized Potential of Teacher-to-Parent Communication: Evidence from a Field Experiment," HKS Faculty Research Working Paper RWP14-049, October 2014: https://www.hks.harvard.edu/publications/underutilized-potential-teacher-parent-communication-evidence-field-experiment. Read 2026-12-01 (summary page only).
- S23: Bergman, P., & Chan, E. W., "Leveraging Parents through Low-Cost Technology: The Impact of High-Frequency Information on Student Achievement," *Journal of Human Resources* 56(1), 125 (2021), doi:10.3368/jhr.56.1.1118-9837R1: https://jhr.uwpress.org/content/56/1/125. Read 2026-12-01 (abstract only; full text paywalled).
- S24: U.S. Department of Justice Civil Rights Division and U.S. Department of Education Office for Civil Rights, "Information for Limited English Proficient (LEP) Parents and Guardians and for Schools and School Districts that Communicate with Them," fact sheet (file dated 2015-01), hosted by the Delaware DOE: https://education.delaware.gov/legacy/wp-content/uploads/sites/4/2024/06/dcl-factsheet-lep-parents-201501.pdf. Read 2026-12-01 (full text).
- S25: Google, Gmail Help, "Send personalized emails with mail merge": https://support.google.com/mail/answer/12921167. No date shown. Read 2026-12-01 (full page).
