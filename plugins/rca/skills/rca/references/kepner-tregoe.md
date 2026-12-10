# Kepner-Tregoe (KT) Problem Analysis — Reference Guide

## What it is
A structured, evidence-based method for identifying the cause of a problem by systematically
comparing what IS affected vs. what IS NOT affected. Developed by Charles Kepner and Benjamin
Tregoe (1958). Particularly powerful when a problem's cause is genuinely unknown and multiple
hypotheses compete.

## When to use
- The cause is truly unknown despite reasonable investigation
- Multiple competing hypotheses need rigorous discrimination
- "Why does this happen on Line A but not Line B?"
- "Why does this affect Product X but not Product Y?"
- Any situation where the key question is "What is distinctive about this failure?"

---

## Step-by-step procedure

### Step 1: Write the problem statement
Be precise: name the object that has the defect, and describe the defect (deviation from standard).

> "[Object] has [deviation]. We don't know why."

### Step 2: Specify the problem — the IS / IS NOT grid

Build a 2-column table. For each dimension, ask: "What IS the case?" and "What IS NOT the case
(but logically could be)?"

The IS NOT column is what makes KT powerful — you are defining the boundaries of the problem by
specifying what is conspicuously absent from the failure pattern.

| Dimension | IS (Affected) | IS NOT (Not affected, but could be) |
|---|---|---|
| **What** (object/product) | Which specific items have the defect? | What similar items do NOT have the defect? |
| **Where** (location) | Where is the defect found? (geography, machine, line, department) | Where is the defect NOT found, though it could be? |
| **When** (timing) | When was the defect first observed? Pattern since then? | When does it NOT occur, though conditions seem the same? |
| **Extent** (magnitude) | How many affected? How severe? | How many not affected? What is the defect NOT doing? |

### Step 3: Identify distinctions
For each IS/IS NOT pair, ask: **"What is distinctive, unique, or different about the IS side
compared to the IS NOT side?"**

Write down all distinctions — what is different about the things that fail vs. those that don't?
These distinctions are the clues.

### Step 4: Identify changes
For each distinction, ask: **"Has anything changed with respect to this distinction?"**
Changes are particularly important because problems usually start when something changes.

### Step 5: Generate hypotheses
For each distinction and associated change, ask: **"How could [this distinction/change] have
caused [the defect]?"**

Write each hypothesis as a causal statement.

### Step 6: Test hypotheses against the IS / IS NOT grid
For each hypothesis, test it: does it explain BOTH the IS and the IS NOT?

A valid root cause hypothesis must:
- Explain why the IS cases are affected
- Explain why the IS NOT cases are NOT affected

If a hypothesis cannot explain the IS NOT cases, it is likely wrong or incomplete. Mark it
accordingly.

### Step 7: Verify the most probable cause
Take the hypothesis (or 1-2 top candidates) that best explains the full IS/IS NOT pattern.
Determine what evidence would confirm or refute it. Gather that evidence.

---

## Output format

```
Problem Statement: [Object + deviation]

IS / IS NOT Grid:
| Dimension | IS | IS NOT | Distinction | Change? |
|---|---|---|---|---|
| What | ... | ... | ... | ... |
| Where | ... | ... | ... | ... |
| When | ... | ... | ... | ... |
| Extent | ... | ... | ... | ... |

Hypotheses:
1. [Hypothesis A] — explains IS? Yes. Explains IS NOT? Yes. → MOST PROBABLE
2. [Hypothesis B] — explains IS? Yes. Explains IS NOT? No (doesn't explain why Y is unaffected). → RULED OUT
3. [Hypothesis C] — explains IS? Partial. Explains IS NOT? Yes. → POSSIBLE, needs data

Verification plan: [What will we test or examine to confirm Hypothesis A?]

Most Probable Cause: [Statement]
```

---

## Facilitation tips

- **The IS NOT column is the hard part.** Users often default to filling in only the IS column.
  Push hard: "What is similar that does NOT have the problem? Why not?" The contrast is the signal.
- **Distinctions ≠ causes.** A distinction (e.g., "Line A uses Supplier X; Line B uses Supplier Y")
  is a clue, not yet a cause. The hypothesis step turns the distinction into a causal explanation.
- **Don't skip the IS NOT test.** This is the most common shortcut that undermines the analysis.
  Every hypothesis must be tested against both sides of the grid.
- **Works well in pairs.** KT benefits from two people — one to propose, one to challenge.

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Weak IS NOT column | Actively brainstorm what logically COULD be affected but isn't |
| Accepting first hypothesis | Systematically test ALL competing hypotheses against the full grid |
| Skipping verification | KT produces the most probable cause — still needs evidence to confirm |
| Mixing "what" with "why" | The grid is about describing the problem; hypotheses come later |
