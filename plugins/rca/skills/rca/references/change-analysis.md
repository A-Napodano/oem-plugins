# Change Analysis — Reference Guide

## What it is
A systematic comparison of a reference (before) state to a current (after) state to identify
what changed, and whether those changes could have caused the problem. Based on the premise
that most problems begin when something changes. Used widely in safety investigations,
industrial troubleshooting, and military operations analysis.

## When to use
- The problem began at a specific, identifiable point in time
- Something changed before the problem appeared (new software, staff, supplier, procedure,
  equipment, environment, configuration, policy)
- "It used to work fine; something changed and now it doesn't"
- Narrows the investigation by eliminating stable, unchanged factors

---

## Step-by-step procedure

### Step 1: Establish the reference state
Define the "before" — when was the system/process working correctly? Be specific:
- Time period (date range)
- Configuration, version, personnel, equipment
- Outcomes/performance metrics during that period

### Step 2: Establish the current state
Define the "after" — what is the current condition? Include:
- Time of onset
- Current configuration, version, personnel, equipment
- Observed problem/deviation

### Step 3: Identify all changes
List every change that occurred between the reference state and current state.
Cast a wide net — changes may be:
- **Technical**: software updates, hardware replacement, new materials/suppliers,
  equipment wear, environmental conditions, calibration drift
- **Human**: new personnel, staff absences/substitutions, training changes, workload changes
- **Process/Procedure**: SOP revisions, new or revised checklists, workflow reorganization
- **Organizational**: management changes, policy updates, regulatory requirements
- **Environmental**: seasonal variation, facility changes, external pressures

Use a structured brainstorm — prompt for each category so obvious changes aren't missed.

### Step 4: Analyze each change
For each identified change, evaluate:
1. **Timing**: Did this change occur before the problem onset? (Changes after onset are not causal)
2. **Relevance**: Is there a plausible mechanism by which this change could cause the observed problem?
3. **Magnitude**: Is the magnitude/nature of the change sufficient to produce the observed effect?
4. **Corroboration**: Is there evidence linking this change to the failure?

Score or classify each change:
- **High** — plausible mechanism, timing matches, some corroborating evidence
- **Medium** — plausible mechanism, timing uncertain or no direct evidence
- **Low** — timing is off, mechanism is speculative, or change is unrelated to failure mode
- **Excluded** — change occurred after onset, or clearly unrelated

### Step 5: Investigate high-priority changes
For changes scored High or Medium, investigate further:
- What exactly changed?
- Was the change authorized and documented?
- Was the change properly tested or validated before deployment?
- Could the change have interacted with another factor?

### Step 6: Link changes to the failure
Construct a causal narrative: how did [Change X] lead to [Failure Y]?
Use 5 Whys or FTA to deepen the analysis from the identified change.

---

## Output format

```
Reference State: [What "good" looked like — when, configuration, performance]
Current State: [What "problem" looks like — when onset, what is different]

Change Inventory:
| # | Change | Category | Date | Priority | Notes |
|---|--------|----------|------|----------|-------|
| 1 | [Change] | Technical | [Date] | High | [Rationale] |
| 2 | [Change] | Personnel | [Date] | Low | Occurred after onset |
| 3 | [Change] | Process | [Date] | Medium | Plausible but unverified |

Priority Investigation:
Change #1: [Detailed analysis of mechanism and evidence]

Causal Link: [Change X] → [Mechanism] → [Observed Failure]

Corrective Action: [Reverse the change, validate, control future changes]
```

---

## Facilitation tips

- **"What changed?" is the only question.** Everything else flows from it.
- **Consider undocumented changes.** Informal changes (a technician "improved" something,
  a workaround became standard practice) are often the most important and least documented.
- **Look for multiple simultaneous changes.** Problems often emerge when two changes interact
  — each alone was harmless, but together they create a vulnerability.
- **Absence of change is also information.** If nothing changed, the problem may be driven
  by gradual wear, accumulation, or an external factor — and a different tool is needed.

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Only looking at authorized changes | Also ask: "What might have changed informally?" |
| Assuming the most recent change is the cause | Evaluate ALL changes by priority, not recency |
| Not establishing a clear reference state | Without a defined "before," comparisons are meaningless |
| Stopping after identifying the change | Use 5 Whys or FTA to understand WHY the change caused the failure |
