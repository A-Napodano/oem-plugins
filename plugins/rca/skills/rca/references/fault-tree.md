# Fault Tree Analysis (FTA) — Reference Guide

## What it is
A top-down deductive technique that starts with an undesired top-level event (the failure) and
systematically works backward to identify all possible combinations of component failures and
human errors that could cause it. Uses Boolean logic gates (AND, OR) to model causal
relationships. Developed for the U.S. Air Force in 1961; widely used in aerospace, nuclear,
defense, and process safety.

## When to use
- Complex technical systems with multiple interacting components
- Need to understand all failure pathways, not just the most obvious one
- Regulatory requirement for formal safety analysis
- Quantitative reliability assessment needed (if failure rate data available)
- Investigating accidents where multiple simultaneous failures occurred

---

## Core logic gates

| Gate | Symbol (text) | Meaning |
|---|---|---|
| **AND gate** | [AND] | ALL inputs must occur for the output event |
| **OR gate** | [OR] | ANY one input is sufficient to cause the output event |
| **Basic event** | ◯ | Fundamental failure; no further decomposition needed |
| **Undeveloped event** | ◇ | Not fully analyzed (data unavailable or out of scope) |
| **Transfer** | △ | Connects to another branch of the tree |

**AND gates** model redundant systems — all layers must fail.
**OR gates** model non-redundant systems — any single point is sufficient.

---

## Step-by-step procedure

### Step 1: Define the top event
Write a specific, unambiguous statement of the failure to analyze.
> "Engine fails to start on demand"
> "Patient receives wrong medication dose"
> "Network authentication service is unavailable"

### Step 2: Identify immediate causes of the top event
Ask: "What events or conditions, individually or in combination, could directly cause [Top Event]?"
- Connect with OR if any one is sufficient
- Connect with AND if all must occur together

### Step 3: Recursively decompose each intermediate event
For each event at Level 1, repeat Step 2:
- What would cause THIS event?
- Connect with appropriate AND/OR gate
- Continue until you reach basic events (no further decomposition needed)

### Step 4: Identify cut sets (qualitative analysis)
A **minimal cut set** is the smallest combination of basic events that, if they all occur,
would cause the top event.

- Single-event cut sets = single points of failure (highest priority)
- Two-event cut sets = require two simultaneous failures
- Larger cut sets = increasingly unlikely

List cut sets in order of size (single > double > triple).

### Step 5: Quantitative analysis (optional, if failure data available)
If failure rates or probabilities are available for basic events:
- Calculate probability of each cut set
- Calculate overall top event probability
- Identify which cut sets dominate the total probability

### Step 6: Identify corrective actions
Focus on:
1. Eliminate single-event cut sets (single points of failure)
2. Add redundancy (change OR structures to AND structures)
3. Improve reliability of events in common-cause failure paths

---

## Abbreviated text representation

Since full graphical FTAs require a diagram tool, represent the tree in text:

```
TOP EVENT: [Statement]
│
├── [AND]
│   ├── Event A: [Description] ◯ Basic Event
│   └── Event B: [Description]
│       │
│       └── [OR]
│           ├── Sub-event B1: [Description] ◯
│           └── Sub-event B2: [Description] ◯
│
└── [OR]
    ├── Event C: [Description] ◯
    └── Event D: [Description] ◯

Minimal Cut Sets:
- {A, B1} — AND gate + OR gate combination
- {A, B2} — AND gate + OR gate combination
- {C} — Single point of failure ⚠
- {D} — Single point of failure ⚠
```

---

## Facilitation tips

- **Maintain a consistent level of abstraction** at each tree level before going deeper.
  Don't mix system-level events with component-level events on the same row.
- **Watch for AND vs. OR errors.** Redundant systems use AND (both must fail). The most
  common error is using OR where AND is correct, which vastly overstates risk.
- **Human errors are valid basic events.** Model them explicitly: "Operator fails to respond
  to alarm within 2 minutes" rather than just "operator error."
- **Document assumptions.** For every undeveloped event (◇), note why it wasn't expanded —
  data gap, out of scope, or sufficiently low probability.

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Vague top event | Make it specific and measurable |
| Mixing AND/OR | Ask: "Does ALL of X need to happen, or just ONE of them?" |
| Missing common-cause failures | Explicitly look for events that could affect multiple branches simultaneously |
| Not identifying single points of failure | Enumerate all cut sets of size 1 |
| Skipping human/organizational events | Explicitly branch for human, procedural, and management failures |
