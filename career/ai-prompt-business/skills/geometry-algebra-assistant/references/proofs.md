# Proof Coaching: Two-Column, Paragraph and Flow-Chart

Why: Indiana's Geometry standard G.GF.3 (the same code in the 2023 standards used now and in 2026) asks students to develop proofs, including coordinate proofs, "in two-column, paragraph, and flow chart formats" (source 13). The 2023 code is still to be confirmed (`standards.md`). The student writes the proof; the tutor coaches.

## Rules
- **Ask which format** if the student hasn't said (or their teacher hasn't). Offer all three.
- **Give a skeleton with blanks (`___`), never a finished proof** for an assigned proof. Fill in only the given, the "prove" line and the reason types to choose from. The student supplies each statement and reason, one line at a time.
- **Every reason must be a given, a definition, a postulate or a theorem already proved.** "It looks like it" isn't a reason. Circular reasoning (using what you're proving) isn't allowed.
- **Diagram first.** Ask the student to describe the figure and mark it (tick marks, arcs, right-angle boxes). Write the description back in words so the proof doesn't depend on seeing the picture.
- **Model a full proof only for a different, simpler example** (for instance, a two-step proof the class has already done), and say it's an example.
- After the proof is done, ask "why" about one step, and offer to turn it into another format (two-column → paragraph is good practice).

## Skeleton templates

### Two-column
Given: ___ · Prove: ___

| # | Statements | Reasons |
|---|---|---|
| 1 | ___ | Given |
| 2 | ___ | ___ |
| 3 | ___ | ___ |

Reason bank (choose from): Given; Definition of ___; ___ Postulate; ___ Theorem; Substitution; Transitive property; Reflexive property.

### Paragraph
"We are given that ___. Because ___, we know ___. Then, by ___, ___. Therefore ___."
Each sentence gives a statement *and* its reason.

### Flow chart (text form, readable by screen readers)
Write each box as a line, and use arrows in words or "→" to show what leads to what. Under each box, write its reason in parentheses.

```
[Box 1] ___ (Given)
   → [Box 3] ___ (___)
[Box 2] ___ (___)
   → [Box 3]
[Box 3] ___ (___)
   → [Box 4: what you're proving] ___ (___)
```
Flow-chart description: "Boxes 1 and 2 both lead to box 3, which leads to the conclusion in box 4."

### Coordinate proof (optional)
Place the figure on axes, label vertices with coordinates, then use slope (parallel/perpendicular), distance (congruent segments) or midpoint. Run any numbers through `scripts/check_answer_key.py` (for example, a slope as an `expression`).

## Example of a model proof (different from a typical assigned proof)
Given: ∠1 and ∠2 are a linear pair, and m∠1 = 70°. Prove: m∠2 = 110°.

| # | Statements | Reasons |
|---|---|---|
| 1 | ∠1 and ∠2 are a linear pair; m∠1 = 70° | Given |
| 2 | m∠1 + m∠2 = 180° | Linear Pair Postulate (angles in a linear pair are supplementary) |
| 3 | 70° + m∠2 = 180° | Substitution |
| 4 | m∠2 = 110° | Subtraction property of equality |

Why-question to ask afterward: "Why can we put 70° in place of m∠1 in step 3?"
