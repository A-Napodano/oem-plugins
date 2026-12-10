# AcciMap — Reference Guide

## What it is
AcciMap (Accident Map) is a sociotechnical accident analysis method based on Jens Rasmussen's
risk management framework. It maps causal contributions to an accident across multiple levels
of a sociotechnical system — from government and regulatory bodies at the top, down through
organizational management, local operations, physical processes, and equipment — and shows the
causal links between decisions and conditions at each level.

Developed by Jens Rasmussen (1997); operationalized by Neville Stanton and colleagues.
Used in major accident investigations, transportation safety, healthcare, and defense.

## When to use
- Complex accidents where "human error" findings from simpler analyses were insufficient
- Organizational and management failures contributed alongside operational errors
- Multiple levels of the system (regulatory, organizational, team, physical) all contributed
- Want to understand SYSTEMIC root causes, not just proximate ones
- Regulatory requirement for systemic investigation (aviation, nuclear, rail)
- Complements Swiss Cheese (which describes WHAT happened) by showing WHY the system
  allowed it to happen at each organizational level

---

## The six system levels (Rasmussen's hierarchy)

| Level | Description | Actors/Elements |
|---|---|---|
| **1 — Government/Regulatory** | Laws, regulations, policy frameworks | Legislatures, regulators, standards bodies |
| **2 — Regulatory bodies/Associations** | Implementation of regulatory frameworks | Industry associations, inspection agencies, accrediting bodies |
| **3 — Company/Organization** | Organizational policies, management decisions, corporate culture | Senior management, safety officers, corporate governance |
| **4 — Management/Supervision** | Local management, supervision, planning | Site managers, department heads, supervisors |
| **5 — Staff/Operations** | Front-line work actions and decisions | Operators, clinicians, pilots, technicians |
| **6 — Physical processes/Equipment** | Technical system behavior | Machines, software, physical environment |

Note: Not all levels will be relevant to every accident. Adapt as needed.

---

## Step-by-step procedure

### Step 1: Establish the event facts
Collect a detailed factual account of the accident: timeline, sequence of events, who did what,
what systems were involved, what the conditions were. Often requires document review, interviews,
and physical evidence.

### Step 2: Identify relevant actors and decisions at each level
Working from top to bottom, for each level ask:
- Who are the relevant actors at this level?
- What decisions, conditions, policies, or actions at this level contributed to (or failed to
  prevent) the accident?
- What resources, constraints, or pressures affected those decisions?

### Step 3: Map causal links between levels
Draw arrows from decisions/conditions at higher levels to the decisions/conditions they
influenced at lower levels. These are the causal pathways that propagated failure from
systemic level to operational level.

A condition at Level 3 (company policy) → influences → a condition at Level 4 (supervisor
behavior) → influences → an action at Level 5 (operator decision) → influences → physical
event at Level 6.

### Step 4: Identify "lost control" vs. "preconditions"
For each level, distinguish:
- **Active contributions**: Decisions or actions that directly contributed to the accident
- **Latent preconditions**: Conditions that were present for a long time and enabled the
  accident to occur when the trigger arose

### Step 5: Validate the map
Test each link: "Is there evidence that this connection exists? Would the accident have been
prevented if this decision/condition had been different?"
Remove speculative links without evidentiary support.

### Step 6: Identify corrective actions by level
For each level, identify what changes would remove or mitigate the contributions. Higher-level
actions (regulatory, organizational) are more enduring; lower-level actions (training, procedures)
are more immediate but less durable.

---

## Output format (text representation)

AcciMaps are typically graphical, with boxes at each level connected by causal arrows. In text:

```
AcciMap: [Accident Name]

LEVEL 1 — Government/Regulatory:
  [Decision/condition A]: [Description of regulatory gap or constraint]
    ↓ contributed to
LEVEL 2 — Regulatory/Association:
  [Decision/condition B]: [How regulatory body applied or failed to apply rules]
    ↓ contributed to
LEVEL 3 — Company/Organization:
  [Decision/condition C]: [Corporate policy, resource decision, cultural norm]
  [Decision/condition D]: [Another organizational factor]
    ↓ C contributed to         ↓ D contributed to
LEVEL 4 — Management/Supervision:
  [Decision/condition E]: [Supervisor decision, planning, goal-setting]
    ↓ contributed to
LEVEL 5 — Staff/Operations:
  [Decision/condition F]: [Operator action, inaction, error, violation]
    ↓ contributed to
LEVEL 6 — Physical Process/Equipment:
  [Event G]: [Technical failure or condition]
    ↓ resulted in
OUTCOME: [Accident/harm]

Causal Summary:
[Narrative connecting the levels]

Corrective Actions by Level:
- Level 1: [Regulatory recommendation]
- Level 2: [Industry/oversight recommendation]
- Level 3: [Organizational recommendation]
- Level 4: [Management recommendation]
- Level 5: [Operational recommendation]
- Level 6: [Technical/engineering recommendation]
```

---

## AcciMap vs. other tools

| Tool | Scope | Best used for |
|---|---|---|
| 5 Whys | Single causal chain | Simple, linear problems |
| Fishbone | One level — causes grouped by category | Brainstorming at operational level |
| Swiss Cheese | Multiple barriers, same system level | Understanding how defenses failed |
| FTA | Technical system, top-down logic | Complex technical failure modes |
| **AcciMap** | All system levels, sociotechnical | Systemic accidents with organizational causes |

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Only completing lower levels | Push to Level 1-3 even if findings are uncomfortable — systemic causes are the leverage points |
| Not establishing evidence for causal links | Each arrow requires evidence; mark speculative links separately |
| Creating only a timeline, not a map | AcciMap shows cross-level causal relationships, not just a sequence of events |
| Not involving organizational actors | Investigators should speak with management and review policy documents, not just front-line staff |
| Overwhelming detail | Focus on causal contributions to this accident; not every organization deficiency belongs on the map |
