# Assistant Knowledge Base: Chunk 3 (Sources 11–15: Science of learning, tutoring, math standards and teaching)

Read 2026-11-28. I opened every page in this chat and read the sections relevant to the four assistants:
- **#11:** the full Deans for Impact PDF (all six question sections; I skipped the reference list). The URL path says 2016, but the file is the **second edition** (PDF created May 18, 2026, with references up to 2026).
- **#12:** the NBER abstract page. I didn't open the full working paper, so this file doesn't report effects by tutor type beyond what the abstract says.
- **#13:** the Indiana Department of Education mathematics standards page, plus three linked PDFs: the 2026 Algebra I standards (introduction and process standards), the 2026 Geometry standards (the Geometry Foundations domain and the list of domains), and the 2026–2023 Algebra I correlation guide (first pages).
- **#14:** the WWC algebra practice guide landing page, plus the linked practice guide summary PDF (for the evidence levels). I didn't open the full guide.
- **#15:** the NCTM Principles to Actions page, plus the linked executive summary PDF (for the eight teaching practices). The landing page names the practices but doesn't list them.

Every claim below comes from a page I opened. No page was blocked.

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

1. **Indiana has new math standards. Schools start using them in the 2027–2028 school year.**
   - The IDOE page lists 2026 standards next to the 2023 and 2020 versions, and says: "Schools should begin to implement these standards starting with the 2027-2028 school year." [S13] D
   - The correlation guide says the State Board adopted the 2026 standards in October 2026. Some standards were renumbered. Essential standards are marked "(E)" and shaded gray. [S13] D
   - The 2026 standards are built from domains, learning outcomes and standards. Algebra I codes look like `AI.NF.2`; Geometry codes look like `G.GF.3`. [S13] D
   - **The GA and DRC should store both the 2023 and 2026 standard codes, use the 2023 codes for this school year, and switch in 2027–28.** Use the correlation guides to map between them. Put this in a `references/standards.md` file, not in the main skill file. I
2. **Use worked examples, including wrong ones, and have students explain them.**
   - The WWC algebra guide's first recommendation is to use solved problems, including problems that show common errors, and to have students explain why an error led to a wrong answer. It also suggests incomplete solved problems, where students fill in missing steps. [S14] D
   - The WWC gave this recommendation a *minimal* level of evidence. One study found negative effects when solved problems were compared with reflective questioning. [S14] D
   - Deans for Impact says worked examples should explain each step, and warns against "procedural copying." It suggests starting beginners with correct examples only, then adding incorrect ones. [S11] R
   - **The GA can offer "find the mistake" and "fill in the missing step" problems. It should always ask the student *why* a step works.** Wrong examples are for students who already have the basics. I
3. **Compare strategies. This has the strongest evidence of the three algebra recommendations.**
   - WWC recommendation 3, "Teach students to intentionally choose from alternative algebraic strategies," got a *moderate* level of evidence. Recommendation 2 (use the structure of algebraic representations) got *minimal*. [S14] D
   - The summary gives sample prompts, for example "Will Devon's strategy always work? What about Elena's?" and "Which strategy do you prefer? Why?" [S14] D
   - **The GA and SH can show two correct solutions side by side and ask which one is more efficient, and why.** I
4. **Use precise math language.** The WWC summary lists imprecise phrases and their precise versions [S14] D:
   - "Move the 5 over" → "Subtract 5 from both sides of the equation."
   - "Use FOIL" → "Use the distributive property."
   - "The numbers cancel out" → "The numbers add to zero" or "divide to one."
   - **Add a "precise language" rule to the GA and DRC skills, with this list in a reference file.** I
5. **Practice should be spaced, effortful, mixed and low-stakes. Feedback should be specific.** [S11] R
   - Space practice: hours or days apart for new material, then weeks and months as it is learned.
   - Use effortful retrieval (write the answer, self-quiz, teach a peer), not just rereading.
   - Start a new skill with one problem type at a time ("blocked"), then mix types ("interleaved") once students are fluent.
   - Good feedback is specific, focused on the task rather than the student, explains how to improve, and suggests strategies.
   - Avoid feedback that can feel like a threat, such as "you are too smart to be making these simple mistakes."
   - **The SH should build spaced, mixed self-quizzes. The DRC should write feedback comments that follow these rules.** I
6. **Students can't judge their own learning. Don't treat "it feels easy" as proof.** [S11] R
   - "Learners are not always accurate in knowing when they have learned and when they have not."
   - Trying to recall something a week later is "a more reliable signal of learning."
   - "Productivity is the same as competence" is a misconception. Strategies like cramming, blocked practice, and "reliance on hints" can inflate the appearance of learning.
   - When students are stuck, teachers can ask "What else can you try?" before stepping in to help.
   - This matches chunk 2's finding that students overrated their own learning with AI help (C21). **The SH should ask "What else can you try?" first, ration hints, and end with a delayed check, such as "Come back in a week and try these again."** I
7. **Match the support to the student's level. This is the core of the DRC.**
   - For beginners: worked examples, shorter spacing, more blocked practice and more teacher-made content. For students with more knowledge: practice problems, self-explanation, longer spacing, interleaved practice and more student-made content. [S11] R
   - To decide if a student is ready, ask "Has the student mastered the prerequisites?" Don't assume content is "developmentally inappropriate." [S11] R
   - "Learning styles" are a myth. Showing information both visually and verbally helps everyone. [S11] R
   - NCTM: equitable access means "accommodating differences to meet a common goal of high levels of learning by all students," not lower expectations for lower tracks. [S15] D
   - **The DRC's tiers should differ in how much support they give, not in the goal. It should check prerequisites before reteaching and never tier by "learning style."** I
8. **Tutoring works, especially during the school day.** In a meta-analysis of tutoring experiments [S12] R:
   - The pooled effect was 0.37 standard deviations.
   - Effects were stronger with teachers and paraprofessionals as tutors than with volunteers or parents.
   - Math tutoring had larger effects in later grades.
   - Tutoring during school had larger effects than tutoring after school.
   - **This supports using the DRC for in-class co-teaching and small-group reteaching. It doesn't show that AI tutors work: none of the studies in the abstract involve AI.** I
9. **NCTM's eight teaching practices give the GA a style checklist.** [S15] D
   - Establish math goals to focus learning.
   - Implement tasks that promote reasoning and problem solving.
   - Use and connect math representations.
   - Facilitate meaningful math discourse.
   - Pose purposeful questions.
   - Build procedural fluency from conceptual understanding.
   - Support productive struggle in learning math.
   - Elicit and use evidence of student thinking.
   - **"Pose purposeful questions," "support productive struggle" and "elicit evidence of student thinking" can join chunk 2's LearnLM areas in the GA's test rubric.** I
10. **Indiana's process standards ask students to check their answers and explain their reasoning.**
    - Process Standard 1: students "check their answers to problems using a different method" and ask "Does this make sense?" [S13] D
    - Process Standard 3: students "construct viable arguments and critique the reasoning of others." [S13] D
    - Geometry standard G.GF.3 asks students to write proofs in "two-column, paragraph, and flow chart formats." [S13] D
    - **The GA should end each problem with "Check it another way," and its geometry mode should support all three proof formats.** I

**For the PC:** none of these five sources are about parent communication. One possible use: when a message explains a student's math progress, it could cite the essential "(E)" standards the student is working on. I

## Limits of this evidence
- WWC rated two of its three algebra recommendations as having only *minimal* evidence. [S14] D
- S12 is a 2020 working paper on human tutoring. I read only the abstract. [S12] R
- S11 is a practitioner summary of cognitive science, not a new study. Its claims rest on the research it cites, which I didn't open. [S11] R
- S15 dates from 2014 and is a professional organization's guidance, not a research review. [S15] D
- I read only the first pages of the Algebra I correlation guide, and I didn't open the Geometry correlation guide. [S13] D

## Claims table

| # | Claim | Source | Label |
|---|---|---|---|
| C26 | Worked examples should explain each step; avoid "procedural copying"; start beginners with correct examples, then add incorrect examples for analysis | S11 | R |
| C27 | Effective practice is spaced, effortful (overt retrieval), interleaved and cumulative once fluent, and low-stakes; good feedback is specific, task-focused and explanatory | S11 | R |
| C28 | Learners misjudge their own learning; delayed recall is a more reliable signal; hints, cramming and blocked practice can inflate the appearance of learning | S11 | R |
| C29 | Support should change with expertise: worked examples and blocked practice early; practice problems, self-explanation and interleaving later. "Learning styles" are a misconception | S11 | R |
| C30 | Tutoring meta-analysis: pooled effect 0.37 SD; stronger for teacher and paraprofessional tutors; math effects larger in later grades; in-school tutoring beats after-school tutoring | S12 | R |
| C31 | Indiana adopted 2026 math standards (State Board, October 2026); schools implement them starting in 2027–2028; essential standards are marked "(E)"; some were renumbered | S13 | D |
| C32 | Indiana Process Standard 1 asks students to check answers with a different method; Process Standard 3 asks them to construct arguments and critique others' reasoning | S13 | D |
| C33 | Geometry standard G.GF.3: develop proofs, including coordinate proofs, in two-column, paragraph and flow chart formats | S13 | D |
| C34 | WWC algebra guide (2015, revised 2019): (1) solved problems, minimal evidence; (2) structure of representations, minimal evidence; (3) choosing among alternative strategies, moderate evidence | S14 | D |
| C35 | WWC recommends incorrect and incomplete solved problems, and precise math language (e.g., "subtract 5 from both sides," not "move the 5 over") | S14 | D |
| C36 | NCTM's eight Mathematics Teaching Practices, including pose purposeful questions, support productive struggle, and elicit and use evidence of student thinking | S15 | D |
| C37 | NCTM: equitable access means accommodating differences to reach a common goal of high learning for all, not different expectations by track | S15 | D |

## Sources
- S11: Deans for Impact, *The Science of Learning*, second edition (developed with Veronica Yan; PDF created May 18, 2026): https://deansforimpact.org/wp-content/uploads/2016/12/The_Science_of_Learning.pdf. Read 2026-11-28.
- S12: Nickow, A., Oreopoulos, P., & Quan, V., "The Impressive Effects of Tutoring on PreK-12 Learning: A Systematic Review and Meta-Analysis of the Experimental Evidence," NBER Working Paper 27476, July 2020: https://www.nber.org/papers/w27476. Read 2026-11-28 (abstract only).
- S13: Indiana Department of Education, "Mathematics" (Indiana Academic Standards): https://www.in.gov/doe/students/indiana-academic-standards/mathematics/, and the linked PDFs "2026 Indiana Academic Standards: Algebra I," "2026 Indiana Academic Standards: Geometry," and the "2026–2023 Indiana Academic Standards Correlation Guide: Algebra I." Read 2026-11-28.
- S14: What Works Clearinghouse, "Teaching Strategies for Improving Algebra Knowledge in Middle and High School Students," practice guide released April 2015, revised January 2019: https://ies.ed.gov/ncee/wwc/PracticeGuide/20, and the summary PDF: https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/wwc_algebra_summary_072115.pdf. Read 2026-11-28 (full guide not opened).
- S15: National Council of Teachers of Mathematics, *Principles to Actions: Ensuring Mathematical Success for All* (first published 2014): https://www.nctm.org/PtA/, and the executive summary: https://www.nctm.org/uploadedFiles/Standards_and_Positions/PtAExecutiveSummary.pdf. Read 2026-11-28.
