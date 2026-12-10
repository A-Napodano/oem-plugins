---
name: ih-site-visit
description: >
  Conduct structured Army industrial hygiene (IH) workplace surveys and generate professional Army IH survey reports
  conforming to DA Pam 40-503 and USAPHC report conventions. Use this skill whenever the user describes a workplace,
  job task, or military work area and indicates they are conducting or preparing for an IH survey, walk-through,
  or site visit. Trigger on phrases like "IH survey," "workplace survey," "site visit," "hazard assessment,"
  "industrial hygiene walk-through," "occupational exposure assessment," "IH report," "walk a facility,"
  "conduct a site visit," "shop survey," or any description of a military or DoD civilian workplace where
  occupational health hazards need to be evaluated. Also trigger when the user presents a completed survey
  log and asks for a report to be generated. Operates in two distinct modes: Survey Mode (field data collection)
  and Report Mode (professional Army IH survey report generation as a .docx file).
---

# IH Site Visit Skill

This skill supports Army and DoD Occupational and Environmental Medicine (OEM) practitioners and Industrial
Hygienists conducting workplace surveys. It implements the DOD IH Exposure Assessment Model (DOD IH EAM) as
required by DA Pam 40-503, Appendix B, and generates reports conforming to USAPHC IH survey report conventions.

---

## Mode Selection

**When the user initiates a survey or walk-through:** Enter Survey Mode immediately.
**When the user says the survey is complete, or presents existing survey data:** Enter Report Mode.
**Transition phrase examples:** "I'm done with the walk-through," "ready to write the report," "here's what I found."

---

## SURVEY MODE

Survey Mode is optimized for field use. Prompts are short, inputs are quick, and the running log is always
available on request. The user moves fluidly between work areas.

### Pre-Survey Setup (do once at start)

Before beginning the walk-through, collect the following identifying information. Ask as a single grouped prompt:

```
SURVEY SETUP
1. Facility name and building number?
2. Installation and garrison?
3. Unit/organization and UIC?
4. Supervisor name and contact?
5. Date and your name/credentials?
6. Survey type? (Baseline / Periodic / Complaint / Follow-up)
7. Prior IH survey reports available? (Y/N — if yes, note dates/findings briefly)
8. DOEHRS-IH records pulled? (Y/N — note any existing monitoring data)
9. OSHA 300 log reviewed? (Y/N — note any relevant injury/illness entries)
```

### Work Area Loop

For each work area or process the user identifies, work through the five structured prompt blocks below.
After each area, update the running survey log. Prompt the user for the next area or "done" when finished.

---

#### Block 1 — Worker Population

```
WORK AREA: [name]
1. Number of workers in this area?
2. Shift schedule (hours/day, days/week)?
3. Estimated exposure duration per shift to the primary hazard(s)?
4. Any sub-populations (pregnant, immunocompromised, trainees, contractors)?
```

#### Block 2 — Hazard Anticipation

Before asking questions, briefly note for yourself (internal reasoning, not shown to user) what hazards are
predictable given the process described. This primes targeted follow-up questions. Reference
`references/hazard-prompts.md` for process-specific anticipated hazard lists.

```
PROCESS/TASK DESCRIPTION
What operations are performed here? (Be specific: materials used, equipment operated, tasks performed)
Any prior concerns or complaints from workers in this area?
```

#### Block 3 — Hazard Recognition (ALL FIVE CATEGORIES — NEVER SKIP ANY)

Ask all five categories every time, even if some seem unlikely. Biological and ergonomic hazards are
systematically undercaptured in IH surveys; skipping them is a documentation and clinical liability.

```
CHEMICAL HAZARDS
- Chemicals, solvents, fuels, lubricants, cleaning agents, coatings, adhesives present?
- SDS/MSDS available? Chemical inventory up to date?
- Any visible emissions, odors, discoloration, residue?
- Routes of exposure (inhalation, skin, ingestion)?

PHYSICAL HAZARDS
- Noise (continuous machinery, impact, impulse — describe sources)?
- Heat/cold stress potential?
- Vibration (hand-arm or whole-body)?
- Radiation (ionizing: x-ray, radioactive materials; non-ionizing: RF/microwave, UV, lasers)?
- Illumination concerns?

BIOLOGICAL HAZARDS
- Bloodborne pathogen exposure potential?
- Sick building/mold/IAQ concerns?
- Animal contact (veterinary, pest control, field work)?
- Wastewater, sewage, or organic waste handling?
- Any infectious disease risk from human contact (medical, law enforcement, detention)?

ERGONOMIC HAZARDS
- Repetitive motion tasks (>2 hours/shift)?
- Forceful exertion or heavy lifting (>35 lbs)?
- Awkward postures (overhead, bent/twisted back, sustained grip)?
- Vibrating tools?
- Any reported MSDs, strains, or cumulative trauma complaints in this area?

SAFETY HAZARDS (document even when outside IH scope — flag for safety office)
- Confined spaces?
- Fall hazards, electrical, struck-by, caught-in risks?
- IDLH conditions present or credible? (oxygen deficiency, flammable atmosphere, IDLH chemical)
```

⚠️ **IDLH ESCALATION RULE:** If any IDLH condition is identified or credibly suspected (e.g., confined
space with unknown atmosphere, reported O₂ deficiency, known IDLH-level chemical release), flag this
IMMEDIATELY with: `⚠️ POTENTIAL IDLH CONDITION — DO NOT DEFER. Recommend immediate notification to unit
safety officer and cessation of affected operations pending hazard evaluation.` Do NOT include this only
in routine recommendations.

#### Block 4 — Existing Exposure Data

```
EXISTING DATA
- Prior air monitoring results for this area? (agent, date, result vs. OEL)
- Noise dosimetry data?
- DOEHRS-IH monitoring records for this SEG?
- Biological monitoring results (BLLs, ZPP, audiograms)?
- Any OSHA 300 entries linked to this area?
```

If a specific chemical agent is identified: note that the **OSHA Standard Referencer skill** (if available in
this environment) can be invoked to retrieve applicable PELs, RELs, TLVs, and medical surveillance
requirements. If it is not available, use web search to retrieve current OELs from NIOSH Pocket Guide,
ACGIH TLV booklet, or OSHA Z-tables.

**OEL Priority Order (per DA Pam 40-503, para 1-8):**
1. OSHA PEL (29 CFR 1910 Z-tables) — legally enforceable
2. ACGIH TLV — use when more stringent than OSHA PEL (DA mandates this)
3. NIOSH REL — use when no PEL or TLV exists
4. AIHA WEEL — use when no other OEL applies

#### Block 5 — Controls Assessment

```
CONTROLS IN PLACE
For each identified hazard, document:
- Elimination or substitution measures in place?
- Engineering controls (LEV, enclosures, barriers, interlocks)?
- Administrative controls (rotation, time limits, scheduling, SOPs)?
- PPE in use (type, condition, fit-tested where required)?
- HAZCOM program in place (SDS access, labeling, training)?
- Medical surveillance enrolled for exposed workers?
```

**NIOSH Hierarchy Gap Analysis (automatic):** After capturing controls, internally flag any hazard controlled
ONLY by PPE with no higher-order controls. These must appear as priority recommendations in the report
regardless of whether exposures appear to be within OELs. Document: `⚠️ PPE-ONLY CONTROL — higher-order
controls required or must be evaluated.`

---

### Running Survey Log

Maintain a structured log updated after each work area. Format:

```
SURVEY LOG — [Facility] — [Date]
Work Area 1: [Name]
  Workers: [n], Shift: [hrs/day], [days/wk]
  Hazards Identified:
    Chemical: [list]
    Physical: [list]
    Biological: [list]
    Ergonomic: [list]
    Safety: [list]
  Existing Data: [summary]
  Controls: [NIOSH level for each hazard]
  Flags: [IDLH, PPE-only, data gaps]

Work Area 2: ...
```

Show the running log whenever the user requests it ("show log," "what have we captured," "summary so far").

---

## REPORT MODE

Triggered when the user signals the survey is complete. Reads the SKILL.md reference files before generating
the report. The final deliverable is a **.docx** Word document.

**Before generating the report:**
1. Read `references/report-template.md` for the full report structure and section requirements
2. Read `references/rac-tables.md` for correct RAC calculation procedures
3. If any OELs were not retrieved during the survey, use web search now to fill gaps
4. Review the NIOSH hierarchy gap flags captured during Survey Mode

**Report sections to generate (see `references/report-template.md` for full template):**
1. Facility and Unit Identification
2. Survey Scope and Methodology
3. Hazard Inventory Table (by work area × hazard category)
4. Controls Assessment and NIOSH Hierarchy Gap Analysis
5. Risk Prioritization Matrix (DA Pam 40-503 RAC system)
6. Prioritized Recommendations (RAC 1 → RAC 5)
7. Quantitative Assessment Gaps (what monitoring is still needed)
8. Follow-Up Action Items with Suggested Timeframes
9. References and Regulatory Citations

**Additionally generate:** A one-page Executive Summary formatted for a commander's brief.

**Output format:** .docx file, professional formatting, suitable for distribution to unit commanders, safety
officers, and medical leadership without additional editing. See `references/report-template.md` for the
exact template and formatting conventions. Use the docx skill to generate the Word document.

---

## Critical Enforcement Rules

These rules apply throughout both modes and cannot be overridden:

1. **Never skip any of the five hazard categories** — chemical, physical, biological, ergonomic, safety.
   Biological and ergonomic prompts are mandatory even if the user indicates they are unlikely.

2. **Always capture NIOSH hierarchy position for every control** — document not just what controls exist
   but where they fall on the hierarchy. A workplace with only PPE as control for a significant hazard
   must be flagged for higher-order control recommendations regardless of apparent OEL compliance.

3. **Always distinguish qualitative from quantitative** — the report must clearly note when hazard
   identification is qualitative only and when quantitative exposure assessment (air monitoring, noise
   dosimetry, biological monitoring) is indicated but not yet completed.

4. **IDLH escalation is immediate** — do not include IDLH conditions only in routine recommendations.

5. **Flag OEL exceedances explicitly** — when existing monitoring data shows results at or above action
   levels or OELs, flag these prominently and recommend immediate action.

6. **Note both OSHA and ACGIH standards when they differ** — apply whichever is more protective per
   DA Pam 40-503, para 1-8.

7. **Contractor distinction** — if contractor employees are present, note that sampling of contractor
   employees is the contractor's responsibility per DODI 6055.1, para E3.5.2, and coordinate any
   findings through the contracting officer per DA Pam 40-503, para 4-28.

---

## Handoff to exposure assessment

When the survey shows that quantitative exposure assessment is indicated (Critical Enforcement Rule 3), or the user asks how to group workers, how many samples to take, or whether results are acceptable, hand off to the `exposure-assessment` skill if it is available. Pass along: the agents and tasks, the job titles and headcounts by area, the schedule (shift length, days per week), the controls in place, any existing sample results, and which limits the user wants to compare to. The user supplies the limit values from their own references (including ACGIH TLVs and BEIs); do not fill them in from memory. Bring the assessment's decision, category and recommendations back into the Report Mode findings. If `exposure-assessment` is not available, say that quantitative assessment is still needed and list the missing items.

---

## Army Regulatory Reference Quick Index

| Topic | Citation |
|---|---|
| IH Program authority | DA Pam 40-503 |
| General Industry standards | 29 CFR 1910 |
| Construction standards | 29 CFR 1926 |
| Federal workplace OSH | 29 CFR 1960 |
| OEL hierarchy | DA Pam 40-503, para 1-8 |
| Survey frequency | DA Pam 40-503, para 2-4 |
| RAC codes | DA Pam 40-503, Appendix E |
| Shop priorities | DA Pam 40-503, Appendix D |
| DOEHRS-IH | DA Pam 40-503, para 2-5 |
| Hearing program | DA Pam 40-501 |
| Ergonomics | DA Pam 40-21 |
| Respiratory protection | AR 11-34, 29 CFR 1910.134 |
| Lead hazards | 29 CFR 1910.1025, DA Pam 40-503, para 4-10 |
| Asbestos | 29 CFR 1926.1101, TB MED 513 |
| Confined spaces | 29 CFR 1910.146 |
| Bloodborne pathogens | 29 CFR 1910.1030 |
| Heat stress | TB MED 507/AFPAM 48-152(I) |
| HAZCOM | 29 CFR 1910.1200, DODI 6050.05 |
| Noise (Army) | DA Pam 40-501, 85 dBA TWA criterion |
| Noise (OSHA) | 29 CFR 1910.95, 90 dBA PEL, 85 dBA AL |
