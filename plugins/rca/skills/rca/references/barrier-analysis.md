# Barrier Analysis — Reference Guide

## What it is
A systematic method for identifying which controls, safeguards, and defenses were present,
and analyzing which failed (or were absent) in a given incident. Barrier Analysis focuses on
the specific mechanisms of protective failure — more granular and actionable than the Swiss
Cheese Model, which it complements.

Widely used in nuclear safety, aviation, military mishap investigation (DoD MIL-STD-882E),
and process safety management.

## When to use
- Incident or accident investigation where protective measures were expected to prevent harm
- Need to generate specific corrective actions tied to specific control failures
- Regulatory requirement to document barrier failures (process safety, nuclear, defense)
- Complementary to Swiss Cheese Model (SCM identifies which layers failed; Barrier Analysis
  details exactly how each barrier failed and what should be done)

---

## Barrier categories

| Type | Description | Examples |
|---|---|---|
| **Physical / Engineering** | Tangible physical barriers that prevent contact with a hazard | Guards, enclosures, interlocks, pressure relief valves, containment vessels |
| **Administrative / Procedural** | Written rules, processes, and documentation systems | SOPs, checklists, permits, two-person integrity, work authorization |
| **Human / Behavioral** | Individual or team actions that serve as controls | Training, supervision, peer checks, situational awareness, crew resource management |
| **Technical / Detection** | Monitoring and alert systems | Alarms, sensors, automated shutoff, limit switches, SCRAM systems |
| **Organizational / Management** | Policies, culture, and resource controls | Safety culture, management oversight, resource allocation, goal-setting |
| **Regulatory / External** | External oversight and compliance requirements | Inspections, audits, licensing, certification |

---

## Barrier status classifications

For each barrier analyzed, assign a status:

| Status | Meaning |
|---|---|
| **Absent** | No barrier of this type existed; it was never designed in |
| **Failed** | Barrier existed but failed to perform its function in this event |
| **Degraded** | Barrier existed but was weakened (worn, bypassed, understaffed, outdated) |
| **Effective** | Barrier existed and worked — prevented further escalation |
| **Not applicable** | This barrier type was not relevant to this hazard/pathway |

---

## Step-by-step procedure

### Step 1: Define the hazard-target pair
Identify:
- **Hazard**: What dangerous agent, energy, or condition was present?
- **Target**: Who or what was harmed or at risk?

Example: Hazard = high-pressure fluid; Target = maintenance technician

### Step 2: Map the energy/hazard pathway
How did the hazard reach the target? Trace the physical, informational, or causal pathway.

### Step 3: Identify all intended barriers
For each step along the pathway, list every barrier that was designed to exist — regardless
of whether it was present or functioning in this event.

Ask:
- What physical controls should have been in place?
- What administrative/procedural controls should have been in place?
- What human checks should have caught this?
- What detection/alert systems should have triggered?
- What organizational controls should have prevented the setup conditions?

### Step 4: Analyze each barrier

For each barrier:
1. Was it present? (Absent vs. present)
2. If present, did it function? (Failed, Degraded, or Effective)
3. If it failed or was degraded, why? (Root cause of the barrier failure)
4. What corrective action would repair or restore this barrier?
5. Should a new barrier be added?

### Step 5: Identify barrier gaps
Are there types of barriers that were never designed in? Absent barriers often represent
the most significant findings — they indicate a systemic gap in hazard management.

### Step 6: Develop corrective actions
Each failed, degraded, or absent barrier generates at least one corrective action.
Prioritize CAs that address multiple barriers or the highest-severity gaps.

---

## Output format

```
Incident: [Brief description]
Hazard: [Agent/energy/condition]
Target: [Person/system/asset at risk]
Pathway: [How hazard reached target]

Barrier Analysis:
| # | Barrier Type | Barrier Description | Status | Failure Reason | CA |
|---|---|---|---|---|---|
| 1 | Physical | Pressure relief valve | Effective | N/A — worked correctly | — |
| 2 | Physical | Lockout/Tagout (LOTO) | Absent | LOTO procedure not required for this task | Revise hazard assessment |
| 3 | Procedural | Work authorization permit | Failed | Permit issued without verification of de-energization | Revise permit requirement |
| 4 | Human | Supervisor verification | Degraded | Supervisor signed without physical verification | Training + accountability |
| 5 | Detection | Pressure gauge visible from work area | Absent | No gauge in task zone | Engineering addition |
| 6 | Organizational | Safety culture — stop-work authority | Degraded | Culture discourages stopping work for safety concerns | Management action |

Key Findings:
1. [Most significant absent barrier — systemic gap]
2. [Most significant failed barrier — most directly contributed to outcome]

Priority Corrective Actions:
1. [Highest priority — most direct CA]
2. ...
```

---

## Integration with Swiss Cheese Model
Swiss Cheese = "Which layers failed and what was the trajectory?"
Barrier Analysis = "For each layer that failed, exactly how did it fail and what fixes it?"

Use Swiss Cheese for the big picture and stakeholder communication; use Barrier Analysis
for generating specific, defensible corrective actions.

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Only analyzing failed barriers | Also document effective barriers — confirms what worked and shouldn't be changed |
| Missing absent barriers | Explicitly brainstorm: "What barriers COULD have existed here but didn't?" |
| Vague barrier descriptions | Be specific: not "training" but "technician trained on task X to standard Y" |
| Corrective actions that restore degraded rather than adding redundancy | Consider whether one repaired barrier is sufficient, or whether additional layers are needed |
