# Assistant Knowledge Base: Chunk 6 (Sources 26–30: FERPA, Indiana AI policy, federal AI funding, AI detector bias, WCAG)

Read 2026-12-02. I opened every page in this chat and read the sections relevant to the four assistants:
- **#26:** the PTAC landing page ("Last Updated: February 2014") and the linked 14-page PDF, "Protecting Student Privacy While Using Online Educational Services: Requirements and Best Practices." I read pages 1–10 (FERPA scope, school official exception, PPRA, best practices, click-wrap). I skipped the remaining examples and appendix.
- **#27:** the IDOE PDF at the listed URL (2 pages, full text). **Note: this file is not IDOE's general AI guidance for schools.** It is "Indiana School and Community Nutrition Policy 2025-01: The Use of Artificial Intelligence," dated May 2025, written for child-nutrition program operators. It mentions that IDOE "has issued guidance for schools on the increased use of AI in educating students," but that guidance is not in this file, and I didn't open it. Only its general data-privacy points carry over.
- **#28:** THE Journal news article (July 23, 2025) summarizing the U.S. Department of Education's July 22, 2025 guidance letter on federal grant funds and AI. The ed.gov original is blocked (see PROGRESS.md), so this is a secondary summary.
- **#29:** the arXiv abstract page for Liang et al., "GPT detectors are biased against non-native English writers" (v3, July 10, 2023). Abstract only; I didn't open the full paper or the published *Patterns* version.
- **#30:** the W3C "How to Meet WCAG (Quick Reference)" page (updated 22 Sep 2025). The page now covers WCAG 2.2, 2.1 and 2.0. I read only the success criteria listed below.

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

1. **Student names and other identifiers from school records are FERPA-protected. Sharing them with an outside provider needs parent consent or a FERPA exception, usually the "school official" exception, which requires the school's "direct control."** [S26] D
   - PII includes direct identifiers ("a student's or other family member's name") and indirect identifiers (such as date of birth).
   - Under the school official exception, the provider must (1) perform a service staff would otherwise do, (2) meet the district's "legitimate educational interest" criteria, (3) be under the district's "direct control" over the records, and (4) use the records only for authorized purposes, with no re-disclosure.
   - Tools that don't need individual student log-ins may disclose no PII at all (the guide's video-tutorial example).
   - De-identified metadata (all direct and indirect identifiers removed) is not FERPA-protected.
   - **Every assistant should tell teachers not to paste student names, IDs, grades tied to names, IEP details or other record data into it unless the district has approved the tool for that data. Default to placeholders ("Student A," merge tags like @FirstName).** I
   - **The PC is the highest-risk assistant: its whole job touches names, grades and absences. It should write templates with merge tags and let the teacher do the merge inside the district's own Gmail and Sheets. It should not ask for the real roster.** I
2. **Teachers shouldn't adopt free or click-to-accept tools on their own.** [S26] D
   - PTAC recommends that free online services "go through the same (or a similar) approval process as paid educational services," and that "teachers and staff not bypass internal controls."
   - Clicking "accept" on a click-wrap Terms of Service makes a contract with the school or district. Districts should "develop policies outlining when individual teachers may download and use Click-Wrap software."
   - Its Example 6 shows a teacher accepting a photo app's terms without reading them; the district found the terms violated FERPA and blocked the service.
   - Parents must be able to get their child's records within 45 days, even when a provider holds them.
   - **The skills' setup notes should say "check that your district has approved this tool," and none of the assistants should recommend sign-up-required outside apps for student use without that caveat.** I
3. **Indiana's one available IDOE AI policy (nutrition programs) says: keep student PII out of public-facing AI tools and follow FERPA and COPPA.** [S27] D
   - "Ensuring that inputs into public-facing AI tools are free from student or child personal identifiable information (PII)."
   - "Ensure compliance with the Family Educational Rights and Privacy Act (FERPA) and the Children's Online Privacy Protection Act (COPPA) before using AI with students."
   - "IDOE will not review and approve use of any specific AI programs"; institutions stay accountable, and AI-made records must still be "legible, accessible, and in a reviewable format."
   - **This supports takeaway 1 for an Indiana district. The instructional AI guidance it refers to still needs to be found and read before SYNTHESIS.md treats anything as "IDOE says" for classrooms.** I
4. **Federal grant guidance (July 2025) lists AI tutoring and AI-based instructional materials as allowable uses, and calls for "educator-led" use.** [S28] D (secondary news summary)
   - Three use cases: AI-based high-quality instructional materials; AI-enhanced high-impact tutoring (including "hybrid models where human tutors are complemented by AI-based learning platforms"); and AI for college and career pathway exploration and advising.
   - Funds may also "train educators, providers, and families to use AI tools effectively and responsibly."
   - Principles: "educator-led, ethical, accessible, transparent, and compliant with data protection regulations." The Secretary's statement stresses "parent and teacher engagement."
   - **The GA and SH fit the tutoring use case best as a supplement to the teacher, not a replacement. The DRC fits the instructional-materials use case. This is a funding signal, not evidence that these tools work.** I
5. **AI-writing detectors misclassify non-native English writing as AI-generated, and simple prompting bypasses them.** [S29] R
   - Several widely used GPT detectors "consistently misclassify non-native English writing samples as AI-generated, whereas native writing samples are accurately identified."
   - "Simple prompting strategies can not only mitigate this bias but also effectively bypass GPT detectors."
   - The authors "caution against their use in evaluative or educational settings."
   - **No assistant should offer to judge whether a student's work is AI-written or recommend a detector. If a teacher asks, the DRC should point to process-based options (drafts, in-class writing, a short conference) and note the bias against English learners.** I
   - **The SH should say plainly what it is for (learning, not producing work to hand in), rather than relying on detection to catch misuse.** I
6. **Materials the assistants produce should meet basic WCAG checks.** [S30] D
   - 1.1.1 Non-text Content (A): text alternatives for non-text content. **The GA should give alt text or a written description for every diagram it describes or creates.** I
   - 1.3.1 Info and Relationships (A) and 2.4.6 Headings and Labels (AA): structure must be real (true headings, lists and tables), and headings must "describe topic or purpose." **Tiered DRC handouts and PC messages should use real headings and lists, not bold or spacing alone.** I
   - 1.4.1 Use of Color (A): color can't be "the only visual means of conveying information." **The DRC shouldn't mark tiers or correct and incorrect answers by color alone; add a label or symbol.** I
   - 1.4.3 Contrast (Minimum) (AA): at least 4.5:1 for normal text and 3:1 for large text.
   - 2.4.4 Link Purpose (A): a link's purpose must be clear from its text or context. **The PC should write "View the unit 3 study guide," not "click here."** I
   - 3.1.1 Language of Page (A) and 3.1.2 Language of Parts (AA): a document's language, and any passage in another language, must be programmatically identifiable. **This matters for translated parent messages (chunk 5, S24).** I
   - 3.1.5 Reading Level (AAA): when text needs reading ability above "lower secondary education level," provide a simpler supplement or version. **This is a sensible target for PC messages and leveled DRC text (it ties to the readability work in chunk 4), but it is AAA, not required at AA.** I

## Limits of this evidence
- S26 is dated February 2014 and predates generative AI. Its FERPA framework still applies, but it doesn't address AI tools directly. The same site notes a separate PPRA document "is currently being reviewed and updated" (Aug 26, 2026 Dear Colleague letter, not opened). [S26] D
- S27 is a nutrition-program policy, not IDOE's classroom AI guidance. The URL list should be corrected, and the classroom guidance found. [S27] D
- S28 is a news summary; the ed.gov letter itself was blocked, so I can't confirm exact wording or any conditions on fund use. [S28] D
- S29: abstract only. I didn't see which detectors, sample sizes or error rates. It's a 2023 study; current detectors weren't tested. [S29] R
- S30 lists WCAG 2.2 by default; I report only the criteria named above, all of which appear in 2.1 and 2.2. Whether the district requires a WCAG level for teacher-made materials is not covered by this source. [S30] D

## Claims table

| # | Claim | Source | Label |
|---|---|---|---|
| C58 | FERPA protects PII from education records; PII includes direct identifiers (student or family member name) and indirect identifiers (e.g., date of birth) | S26 | D |
| C59 | Disclosing PII to a provider needs written parent consent or a FERPA exception; the school official exception has four conditions, including "direct control" and no re-disclosure | S26 | D |
| C60 | Online services that don't require individual student log-ins may involve no FERPA-protected PII; fully de-identified metadata is not FERPA-protected | S26 | D |
| C61 | PTAC recommends free online services go through the same or a similar approval process as paid ones; teachers shouldn't bypass internal controls; click-wrap acceptance forms a contract | S26 | D |
| C62 | Parents must be given access to education records within 45 days, including records a provider holds | S26 | D |
| C63 | IDOE nutrition policy 2025-01 (May 2025): keep student PII out of public-facing AI tools; ensure FERPA and COPPA compliance before using AI with students; IDOE won't approve specific AI programs | S27 | D |
| C64 | ED's July 22, 2025 letter (per THE Journal): federal funds may support AI-based instructional materials, AI-enhanced high-impact tutoring (including hybrid human/AI models) and AI career advising; use should be educator-led, ethical, accessible, transparent and privacy-compliant | S28 | D |
| C65 | Widely used GPT detectors consistently misclassify non-native English writing as AI-generated; simple prompting bypasses them; the authors caution against use in educational settings | S29 | R |
| C66 | WCAG 1.1.1 (A) requires text alternatives; 1.3.1 (A) requires structure to be programmatically determinable; 2.4.6 (AA) requires descriptive headings and labels | S30 | D |
| C67 | WCAG 1.4.1 (A): color is not the only means of conveying information; 1.4.3 (AA): 4.5:1 contrast for text, 3:1 for large text | S30 | D |
| C68 | WCAG 2.4.4 (A): link purpose clear from text or context; 3.1.1 (A) and 3.1.2 (AA): page and passage languages programmatically identifiable | S30 | D |
| C69 | WCAG 3.1.5 (AAA): provide supplemental content or a simpler version when text requires reading ability above lower secondary level | S30 | D |

## Sources
- S26: U.S. Department of Education, Privacy Technical Assistance Center (PTAC), "Protecting Student Privacy While Using Online Educational Services: Requirements and Best Practices," February 2014: https://studentprivacy.ed.gov/resources/protecting-student-privacy-while-using-online-educational-services-requirements-and-best (PDF linked from that page). Read 2026-12-02 (landing page and PDF pages 1–10).
- S27: Indiana Department of Education, "Indiana School and Community Nutrition Policy 2025-01: The Use of Artificial Intelligence," May 2025 (PDF created May 5, 2025): https://secure.in.gov/doe/files/AI-Policy-Final.pdf. Read 2026-12-02 (full text, 2 pages).
- S28: Kelly, R., "ED Offers Guidance on the Use of Federal Grants to Support Learner Outcomes with AI," THE Journal, July 23, 2025: https://thejournal.com/Articles/2025/07/23/ED-Offers-Guidance-on-the-Use-of-Federal-Grants-to-Support-Learner-Outcomes-with-AI.aspx. Read 2026-12-02 (full article; ed.gov original not opened).
- S29: Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J., "GPT detectors are biased against non-native English writers," arXiv:2304.02819, v1 April 6, 2023, v3 July 10, 2023 (published in *Patterns*): https://arxiv.org/abs/2304.02819. Read 2026-12-02 (abstract only).
- S30: W3C Web Accessibility Initiative, "How to Meet WCAG (Quick Reference)," updated 22 Sep 2025: https://www.w3.org/WAI/WCAG21/quickref/. Read 2026-12-02 (selected success criteria only).
