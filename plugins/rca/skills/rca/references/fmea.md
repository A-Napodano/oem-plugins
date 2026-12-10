# Failure Modes and Effects Analysis (FMEA) — Reference Guide

## What it is
A proactive, bottom-up systematic method for identifying potential failure modes in a system,
process, or design — and analyzing the effect of each failure on system performance. Used
to prioritize risks and target preventive actions before failures occur.

Variants:
- **Design FMEA (DFMEA)** — analyzes product/component design
- **Process FMEA (PFMEA)** — analyzes manufacturing or service processes
- **System FMEA (SFMEA)** — analyzes overall system interactions
- **Healthcare FMEA / HFMEA** — clinical process failure analysis

## When to use
- New product or process design
- Process changes, equipment changes, new suppliers
- Regulatory requirement (FDA, ISO 9001, IATF 16949, AS9100, Joint Commission)
- Proactive risk identification before deployment
- Following a near-miss or failure in a related system

---

## Core concept: Risk Priority Number (RPN)

```
RPN = Severity (S) × Occurrence (O) × Detection (D)
```

Each scored 1-10:

| Score | Severity (S) | Occurrence (O) | Detection (D) |
|---|---|---|---|
| 1 | No effect | Failure virtually impossible | Certainty of detection |
| 2-3 | Minor effect | Very low probability | Very high probability of detection |
| 4-6 | Moderate effect | Moderate probability | Moderate probability |
| 7-8 | High effect; system degraded | High probability | Low probability |
| 9 | Very high; safety/regulatory risk | Very high | Very low |
| 10 | Hazardous; no warning | Failure is certain | Cannot be detected |

⚠️ **Important:** RPN alone can be misleading. A low-frequency, undetectable, catastrophic
failure (S=10, O=2, D=10 → RPN=200) may be higher priority than a frequent, obvious nuisance
(S=3, O=8, D=1 → RPN=24). Always consider severity independently.

---

## Step-by-step procedure

### Step 1: Define scope and assemble the team
- What system, subsystem, process, or component is being analyzed?
- Assemble a cross-functional team: design, manufacturing, quality, safety, and end-user
  perspectives should be represented.

### Step 2: List all functions / process steps
Break the system or process down into discrete functions, components, or process steps.
Each will be analyzed separately.

### Step 3: Identify potential failure modes
For each function/step, ask: "In what ways could this fail to perform its intended function?"
A failure mode is a specific way something can fail — not the cause, not the effect.
> Function: "Seal prevents fluid leakage"
> Failure mode: "Seal cracks under thermal cycling"

### Step 4: Identify potential effects of each failure
For each failure mode, ask: "What would the customer/user/system experience if this failure occurred?"
Describe effects at the immediate, subsystem, and system level.

### Step 5: Assign Severity (S) score
Score the effect of the worst-case failure mode on the customer/end-user.
Note: Severity is about the effect, not the likelihood of occurrence.

### Step 6: Identify potential causes of each failure mode
For each failure mode, list all potential causes. This is where the preventive focus lives —
causes drive the occurrence score and suggest actions.

### Step 7: Assign Occurrence (O) score
Score the likelihood that the cause will occur given current controls.

### Step 8: Identify current detection controls
List the controls currently in place to detect the failure mode or its cause before reaching
the customer/next process step.

### Step 9: Assign Detection (D) score
Score how well current detection controls would identify the failure. Lower score = better detection.

### Step 10: Calculate RPN
RPN = S × O × D

### Step 11: Prioritize and develop actions
- Address all failure modes with S=9 or 10 regardless of RPN
- Target the highest RPN items for action
- Develop recommended actions for each: What? Who? By when?

### Step 12: Re-score after actions (AP — Action Priority)
After actions are implemented, re-score S, O, and D. Calculate revised RPN to confirm improvement.
Note: Severity can almost never be reduced (the failure mode still has the same worst-case effect);
focus on Occurrence and Detection.

---

## FMEA worksheet structure

```
| Item/Function | Failure Mode | Effect(s) | S | Cause(s) | O | Controls | D | RPN | Action | Owner | Due | S' | O' | D' | RPN' |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Step/Component] | [How it fails] | [What customer sees] | [1-10] | [Why it fails] | [1-10] | [Current detection] | [1-10] | [S×O×D] | [Recommended action] | | | | | | |
```

---

## Healthcare FMEA (HFMEA) adaptation
The Joint Commission / VA NCPS HFMEA uses Hazard Score = S × P (probability), with a decision
tree to determine whether the failure mode is actionable. Steps:
1. Define the process topic
2. Assemble the team
3. Map the process (flow diagram)
4. Conduct FMEA (hazard analysis)
5. Actions and outcome measures

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Using RPN as the only prioritizer | Separately flag all S≥9 items |
| Confusing failure mode with effect | Failure mode = how it fails; effect = what happens because it failed |
| Vague causes | Push for specific, actionable causes (not "human error" but "procedure does not specify correct torque") |
| Over-long worksheets, no action | Focus FMEA on the highest-risk items; complete it in phases if needed |
| Never updating after actions | FMEA is a living document — re-score after corrective actions |
