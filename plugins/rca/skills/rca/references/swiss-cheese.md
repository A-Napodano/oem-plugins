# Swiss Cheese Model — Reference Guide

## What it is
A model of accident causation that depicts a system's defenses as a series of slices of
Swiss cheese — each layer represents a barrier or safeguard, and each hole represents a
latent weakness or failure mode. An accident occurs when holes in all layers momentarily
align, allowing a hazard trajectory to penetrate from source to target.

Developed by James Reason (1990). Dominant model in aviation safety, healthcare patient
safety, nuclear safety, and military operations safety.

## When to use
- Post-incident analysis of a safety event or adverse outcome
- Multiple defensive layers existed but were all breached
- Human factors (active failures) AND systemic conditions (latent failures) both contributed
- Want to understand and communicate HOW a serious accident occurred despite safeguards
- Healthcare: sentinel events, near-misses, patient safety reviews
- Military: serious incident reviews, mishap investigations
- Aviation: accident/incident analysis

---

## Core concepts

### Active failures
Unsafe acts by people at the "sharp end" of a system (operators, pilots, clinicians,
technicians). Their effects are immediate and obvious. Examples:
- Forgetting to check a critical parameter
- Selecting the wrong medication
- Misreading an instrument

### Latent conditions / Latent failures
Resident pathogens in the system — pre-existing weaknesses created by decisions made at
higher organizational levels (designers, managers, policymakers). They remain dormant until
they combine with active failures or other conditions to create an opportunity for accident.
Examples:
- Inadequate staffing
- Poor equipment design
- Ambiguous SOPs
- Production pressure overriding safety culture
- Inadequate training
- Flawed communication systems

### The trajectory of opportunity
An accident occurs when a specific hazardous trajectory penetrates all layers simultaneously.
Holes change in size and position over time. Most near-misses occur when the trajectory is
blocked by at least one intact barrier.

---

## Step-by-step procedure

### Step 1: Define the hazard and the outcome
- **Hazard**: What dangerous agent, condition, or energy was present?
- **Outcome**: What harm occurred (or nearly occurred)?

### Step 2: Identify the defensive layers
List all the barriers that existed in the system designed to prevent this outcome.
Common layer categories:

| Layer type | Examples |
|---|---|
| **Technical/Engineering** | Alarms, interlocks, guards, redundant systems, fail-safes |
| **Procedural/Administrative** | SOPs, checklists, protocols, double-checks |
| **Human/Team** | Training, supervision, peer checks, communication |
| **Organizational** | Policies, safety culture, resource allocation, staffing |
| **Regulatory/Oversight** | Inspections, audits, certification requirements |

### Step 3: Analyze each layer — what failed?
For each layer, determine:
1. Was this barrier present and intended to prevent the outcome?
2. Did this barrier fail in this event?
3. If so, what was the hole? (What specific weakness allowed the hazard to pass through?)
4. Was this failure an active failure (sharp-end error) or a latent condition?

### Step 4: Trace the trajectory
Reconstruct how the hazardous trajectory passed through each failed layer. Show the sequence:
- Layer 1 failed because → [specific failure]
- Layer 2 failed because → [specific failure]
- Layer 3 failed because → [specific failure]
- Layer N (no remaining barrier) → Outcome

### Step 5: Identify latent conditions
For each hole, ask: "What systemic condition enabled this hole to exist?"
These are the latent failures that will recur in future events if not addressed.
They are usually found in:
- Management decisions (resource allocation, policy)
- Organizational culture (production vs. safety priorities)
- System design (interface design, workflow design)
- Training and competency management

### Step 6: Corrective actions by layer
For each failed layer, identify:
1. **Immediate CA**: Repair this specific hole in this layer
2. **Systemic CA**: Address the latent condition that created the hole
3. **Preventive PA**: Strengthen adjacent layers to increase redundancy

---

## Output format

```
Event: [Outcome]
Hazard: [What dangerous condition was present]

Defensive Layers Analysis:
Layer 1 — [Layer name/type]
  Purpose: [What this barrier was designed to prevent]
  Failure: [How it failed in this event]
  Type: Active failure / Latent condition
  Latent root: [What systemic condition created this hole]
  CA: [Action to repair this layer]

Layer 2 — [Layer name/type]
  [Same structure]

...

Trajectory of Opportunity:
[Hazard] → penetrated Layer 1 via [failure] → penetrated Layer 2 via [failure] → ... → [Outcome]

Key Latent Conditions:
1. [Latent condition] → present in [which layers]
2. [Latent condition] → present in [which layers]

Priority Corrective Actions:
1. [Action addressing latent condition #1 — highest leverage, multiple layers]
2. [Action to restore Layer X]
3. [Action to add new defensive layer]
```

---

## Important nuance: James Reason's distinction

**Person approach** (common but counterproductive): Focus on the individual who made the
active failure — blame, retrain, discipline. This does not address the latent conditions that
will produce the same outcome with a different person next time.

**Systems approach** (Reason's recommendation): Manage the latent conditions. Accept that
humans are fallible; design systems that are error-tolerant and make the right action easy
and the wrong action hard.

The Swiss Cheese model supports the systems approach. When the analysis produces "the nurse
administered the wrong drug" as the conclusion, it has failed. When it produces "the medication
dispensing system allowed look-alike drugs to be stored adjacently with no visual differentiator,
and the double-check protocol was routinely bypassed due to staffing pressure" — that is a
Swiss Cheese analysis.

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Stopping at active failures | Always ask: what latent conditions enabled each failure? |
| Treating layers as binary (pass/fail) | Holes vary in size; partial barriers matter |
| Missing latent organizational causes | Explicitly probe management, policy, and culture |
| Only reactive use | Swiss Cheese can also be used proactively — map existing holes before an event |
