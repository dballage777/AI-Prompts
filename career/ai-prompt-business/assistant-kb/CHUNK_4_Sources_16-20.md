# Assistant Knowledge Base: Chunk 4 (Sources 16–20: HS math curriculum, LLM math reliability, UDL, readability, adolescent literacy)

Read 2026-11-30. I opened every page in this chat and read the sections relevant to the four assistants:
- **#16:** the Open Up High School Math landing page, the Geometry student unit list, and the Geometry family materials page (family letter). The Geometry **teacher materials page requires a login**, so I didn't read any lesson plans.
- **#17:** the arXiv abstract page for GSM-Symbolic (version 2, revised August 27, 2025). I didn't open the full paper.
- **#18:** the CAST UDL Guidelines 3.0 home page (the full list of guidelines and considerations).
- **#19:** the UCF STARS record page for the 1975 Kincaid et al. report. **The PDF download was blocked (HTTP 403)**, so I couldn't read the formulas themselves. This file doesn't state the Flesch-Kincaid formula or its grade-level cutoffs.
- **#20:** the WWC adolescent literacy practice guide landing page, plus the full guide PDF (Table 2 evidence levels, the checklist for each recommendation, and the Recommendation 2 evidence section).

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

1. **AI math reasoning breaks easily. The GA must check its own work, especially on word problems.** [S17] R
   - Every model tested scored lower when only the numbers in a question were changed.
   - Performance "significantly deteriorates as the number of clauses in a question increases."
   - Adding one clause that seems relevant but doesn't matter caused drops of "up to 65%" across all state-of-the-art models tested.
   - The authors hypothesize that current models "replicate reasoning steps from their training data" rather than reason logically.
   - **The GA should: (a) check every numeric answer a second way (this matches Indiana Process Standard 1 from chunk 3); (b) list which facts in a word problem matter and which don't before solving; (c) be tested with number-swapped and extra-clause versions of each test problem, not just textbook problems.** I
   - **The DRC should check answer keys it generates the same way, because a wrong key spreads to every student.** I
2. **Open Up HS Math follows a "learn the concept first, then get fluent" cycle.** [S16] D
   - Every lesson is built around the "5 Practices for Orchestrating Productive Mathematics Discussions" (Smith & Stein, 2018).
   - The family letter says the approach "always begins by developing conceptual understanding" with a task where students "use their own logic," then moves students toward fluency once a need for more efficient methods is clear.
   - After each lesson, students do "Ready, Set, Go" homework. Worked examples for those problems are often in the lesson's "Retrieval" section. Students keep "Takeaway" notes and use "Self-Assessments."
   - Geometry has nine units: transformations and symmetry; congruence, construction and proof; geometric figures; similarity and right-triangle trig; circles (two units); connecting algebra and geometry; modeling; probability.
   - **The GA and SH should ask a student to try their own approach first, then show the efficient method. The SH can ask "What do your Takeaway notes say?" before helping.** I
   - **The PC can borrow the family letter's advice when writing math updates: value the classroom task, treat mistakes as learning, check the student's Takeaway notes and Self-Assessments.** I
3. **UDL 3.0 gives the DRC a ready-made checklist.** [S18] D
   - The goal of UDL is "learner agency that is purposeful & reflective, resourceful & authentic, strategic & action-oriented."
   - There are three principles (engagement, representation, action & expression) and nine guidelines, each with numbered considerations.
   - Considerations most useful for math: 2.1 "Clarify vocabulary, symbols, and language structures"; 2.2 "Support decoding of text, mathematical notation, and symbols"; 3.1 "Connect prior knowledge to new learning"; 5.3 "Build fluencies with graduated support for practice and performance"; 8.2 "Optimize challenge and support"; 8.5 "Offer action-oriented feedback."
   - **The DRC should tag each differentiated version with the UDL consideration it uses (for example, "2.2: notation key added"). Store the full list in a reference file.** I
   - The CAST site says UDL is "supported by evidence," but the home page doesn't give that evidence. I didn't open it. [S18] D
4. **Explicit vocabulary and comprehension-strategy instruction have *strong* evidence.** WWC adolescent literacy guide, Table 2 [S20] D:
   - 1. Provide explicit vocabulary instruction: **Strong**.
   - 2. Provide direct and explicit comprehension strategy instruction: **Strong**.
   - 3. Provide opportunities for extended discussion of text meaning: **Moderate**.
   - 4. Increase student motivation and engagement: **Moderate**.
   - 5. Make intensive, individualized interventions by trained specialists available to struggling readers: **Strong**.
   - The guide covers grades 5–12 and was released in August 2008.
5. **What the literacy guide's checklist says to do.** [S20] D
   - Vocabulary: repeated exposure to new words in multiple contexts; chances to use new words in discussion, writing and reading; teach strategies for learning words independently.
   - Comprehension strategies (summarizing, asking and answering questions, paraphrasing, finding the main idea): model them, give guided practice with feedback, then independent practice. Make sure the text "is appropriate for the reading level of students."
   - Interventions: "the greater the instructional need, the more intensive the intervention." Intensity depends most on group size and instructional time.
   - **The DRC's reading-support tier for math word problems should include a short vocabulary preview and one modeled comprehension step ("What is the problem asking? Restate it in your own words"). Lower the reading level, not the math.** I
   - **The SH can ask students to paraphrase a problem or summarize a section before solving or studying it.** I
   - **The DRC must not act as the "trained specialist" intervention. When a teacher describes a student with serious reading difficulties, it should suggest involving the reading specialist.** I
6. **Readability formulas came from adult Navy readers, not high school students.** [S19] R
   - The 1975 report recalculated three formulas (Automated Readability Index, Fog Count, Flesch Reading Ease) for Navy use.
   - They were derived from 531 Navy enlisted personnel at four technical training schools, tested with the Gates-McGinitie reading test (spelled as on the record page) and 18 passages from Navy training manuals.
   - **Use grade-level scores as a rough check only. The DRC and PC can report a readability estimate for a leveled passage or parent letter, but a teacher should still read it.** I
   - I couldn't open the report's PDF (blocked), so I'm not stating the formula or how well it predicts comprehension. I

**For the PC:** S16's family letter is a model of plain, supportive language for parents about math, and S19 supports checking reading level as one signal (with the limits above). The other sources don't address parent communication. I

## Limits of this evidence
- S17 tested grade-school word problems (GSM8K), not high school algebra or geometry. I read only the abstract, so I don't have model-by-model results. [S17] R
- S16 is a curriculum publisher's own description, not an evaluation. Teacher materials were behind a login. [S16] D
- S18's home page lists the guidelines but doesn't cite evidence for any single consideration. [S18] D
- S20 is from 2008 and is about reading, not math. Its findings on vocabulary and comprehension apply to math word problems only by inference. [S20] D
- S19's PDF was blocked. Everything I say about it comes from the record page. [S19] R

## Claims table

| # | Claim | Source | Label |
|---|---|---|---|
| C38 | Open Up HS Math structures every lesson around the "5 Practices for Orchestrating Productive Mathematics Discussions" (Smith & Stein, 2018) | S16 | D |
| C39 | Open Up's learning cycle starts with conceptual understanding through a student-driven task, then moves to fluency; daily "Ready, Set, Go" homework, with worked examples in the "Retrieval" section; students keep Takeaway notes and use Self-Assessments | S16 | D |
| C40 | LLM math performance drops when only the numbers in a question change, and as the number of clauses increases | S17 | R |
| C41 | Adding one seemingly relevant but irrelevant clause caused drops of up to 65% across state-of-the-art models; the authors hypothesize models replicate reasoning steps from training data | S17 | R |
| C42 | UDL Guidelines 3.0: goal is learner agency; three principles; nine guidelines with numbered considerations, including 2.2 (decoding mathematical notation) and 8.2 (optimize challenge and support) | S18 | D |
| C43 | Kincaid et al. (1975) recalculated ARI, Fog Count and Flesch Reading Ease from 531 Navy enlisted personnel tested on 18 Navy manual passages | S19 | R |
| C44 | WWC adolescent literacy (2008, grades 5–12): explicit vocabulary instruction, explicit comprehension strategy instruction and specialist interventions have strong evidence; extended discussion and motivation have moderate evidence | S20 | D |
| C45 | WWC: comprehension strategies (summarizing, questioning, paraphrasing, main idea) should be modeled, then practiced with guidance and feedback, then independently; text should fit students' reading level | S20 | D |
| C46 | WWC: intervention intensity should match need, and intensity depends most on group size and instructional time | S20 | D |

## Sources
- S16: Open Up Resources, "Open Up High School Math" curriculum access page: https://access.openupresources.org/curricula/our-hs-math/index.html, plus the Geometry student page (…/en/aga/geometry/index.html) and Geometry family materials page (…/en/aga/geometry/family.html). No publication date shown. Read 2026-11-30 (teacher materials require login).
- S17: Mirzadeh, I., Alizadeh, K., Shahrokhi, H., Tuzel, O., Bengio, S., & Farajtabar, M., "GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in Large Language Models," arXiv:2410.05229 (submitted October 7, 2024; v2 August 27, 2025; ICLR camera-ready): https://arxiv.org/abs/2410.05229. Read 2026-11-30 (abstract only).
- S18: CAST, *UDL Guidelines* version 3.0: https://udlguidelines.cast.org/. No date shown on the page. Read 2026-11-30.
- S19: Kincaid, J. P., Fishburne, R. P., Rogers, R. L., & Chissom, B. S., "Derivation of New Readability Formulas (Automated Readability Index, Fog Count and Flesch Reading Ease Formula) for Navy Enlisted Personnel," Research Branch Report 8-75, 1975: https://stars.library.ucf.edu/istlibrary/56/. Read 2026-11-30 (record page only; PDF blocked).
- S20: What Works Clearinghouse, "Improving Adolescent Literacy: Effective Classroom and Intervention Practices," practice guide released August 2008: https://ies.ed.gov/ncee/wwc/PracticeGuide/8, and the full guide: https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/adlit_pg_082608.pdf. Read 2026-11-30.
