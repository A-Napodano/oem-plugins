# Bowtie Analysis — Reference Guide

## What it is
A risk visualization and management method that places a central "Top Event" (the loss of
control of a hazard) at the center of a bowtie shape, with threats on the left leading TO
the top event, and consequences on the right flowing FROM it. Barriers (preventive controls)
on the left prevent threats from causing the top event; barriers (mitigating controls) on the
right prevent or reduce consequences once the top event occurs.

Widely used in oil & gas (Shell developed the original method), aviation, railways, process
safety, healthcare, and military HSE management.

## When to use
- Operational risk management for ongoing hazards
- Regulatory compliance and risk registers (especially process safety)
- Post-incident analysis showing where barriers failed (left side) and why consequences
  weren't mitigated (right side)
- Communicating risk management to stakeholders and regulators
- Bidirectional view needed: both prevention AND consequence management

---

## Anatomy of a Bowtie

```
THREAT 1 ──── [Barrier] ────┐
                            │
THREAT 2 ──── [Barrier] ────┤
                            ├──── TOP EVENT ────┬──── [Barrier] ──── CONSEQUENCE 1
THREAT 3 ──── [Barrier] ────┤                   │
              [Barrier] ────┘                   ├──── [Barrier] ──── CONSEQUENCE 2
                                                │
                                                └──── [Barrier] ──── CONSEQUENCE 3
```

- **Threats**: Hazardous events or conditions that can cause the top event (left side)
- **Top Event**: The moment of loss of control — where the hazard is released (center)
- **Consequences**: The outcomes that can result from the top event (right side)
- **Prevention barriers** (left): Controls that prevent threats from causing the top event
- **Mitigation barriers** (right): Controls that limit or prevent consequences after the top event
- **Escalation factors**: Conditions that degrade or defeat a barrier
- **Escalation factor controls**: Controls that prevent escalation factors from occurring

---

## Step-by-step procedure

### Step 1: Define the top event
The top event is NOT the hazard itself, and NOT the consequence. It is the specific moment
when control of the hazard is lost.

> Hazard: High-pressure compressed gas
> Top event: Loss of containment of compressed gas
> NOT: "Gas leak" (too vague) or "explosion" (a consequence)

The top event should be specific and observable.

### Step 2: Identify threats (left side)
List all distinct scenarios that could lead to the top event. Each thread is a
separate threat path:
- Equipment failure (corrosion, fatigue, overpressure)
- Human error (wrong valve, incorrect maintenance)
- External events (impact, weather, third-party action)
- Organizational (management of change failure, wrong material)

### Step 3: Identify consequences (right side)
List all distinct outcomes that could result if the top event occurs:
- Consider: people, environment, assets, reputation, regulatory, business continuity
- Different consequences may require different mitigation paths

### Step 4: Identify prevention barriers (left side)
For each threat, identify what barriers exist between the threat and the top event:
- Physical: pressure relief, material specifications, isolation valves
- Procedural: inspection schedules, permit-to-work, management of change
- Human: operator monitoring, safety observations, competency verification
- Technical: automated shutoff, leak detection

### Step 5: Identify mitigation barriers (right side)
For each consequence, identify what barriers exist between the top event and the consequence:
- Emergency response: firefighting, evacuation, spill containment
- Technical: HVAC, deluge systems, blast walls
- Procedural: emergency plans, drills, notification systems

### Step 6: Identify escalation factors and their controls
For each barrier, ask: "What could defeat or degrade this barrier?"
These are escalation factors. Then ask: "What controls prevent the escalation factor?"
- Escalation factor: Maintenance backlog could delay inspection
- Escalation factor control: Mandatory maintenance KPI with management review

### Step 7: Assess barrier quality
Evaluate each barrier:
- **Effective**: Adequately designed and managed
- **Degraded**: Present but weakened (outdated, understaffed, inadequately maintained)
- **Failed**: Not functioning in the event being analyzed
- **Missing**: Should exist but doesn't

### Step 8: Post-incident application
For a reactive analysis, mark which barriers failed on each side of the bowtie to reconstruct
what happened. This shows:
- Which threat pathway was active
- Which prevention barriers failed or were absent
- Which mitigation barriers failed or were absent
- What consequence resulted

---

## Output format

```
TOP EVENT: [Specific loss-of-control event]
Hazard: [Underlying hazard]
System/Process: [Context]

LEFT SIDE — Prevention:

Threat 1: [Description]
  Barriers: [List with status: Effective/Degraded/Failed/Missing]
  Escalation factors: [What could defeat each barrier]
  Escalation controls: [Controls on escalation factors]

Threat 2: [Description]
  [Same structure]

RIGHT SIDE — Mitigation:

Consequence 1: [Description]
  Barriers: [List with status]
  ...

[In post-incident analysis, mark which barriers failed in this event]

Barrier Failures (this event):
- Left side, Threat [X], Barrier [Y]: Failed because [reason]
- Right side, Consequence [Z], Barrier [W]: Absent

Priority Actions:
1. [Repair/add prevention barrier — addresses which threat(s)]
2. [Repair/add mitigation barrier — addresses which consequence(s)]
```

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Defining top event as too vague | Make it specific and observable: not "fire" but "ignition of released hydrocarbon" |
| Confusing threat with cause | Threats are proximate initiating events, not root causes |
| Listing too many top events | One bowtie per hazard + top event pair; create separate bowties for different scenarios |
| Generic barriers | Make each barrier specific and verifiable: not "training" but "annual competency assessment for operators on procedure X" |
| Not maintaining the bowtie | Bowtie is a living document — update when barriers, threats, or processes change |
