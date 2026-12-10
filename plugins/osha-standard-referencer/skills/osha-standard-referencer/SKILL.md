---
name: osha-standard-referencer
description: >
  Use this skill for any query involving OSHA standards, occupational exposure limits, regulatory requirements, or medical surveillance in an OEM clinical context. Trigger when the user names a chemical, hazard, or job task and asks what standard applies, what the PEL/REL/TLV is, what medical surveillance is required, or what CFR citation governs it. Also trigger when the user describes a clinical OEM encounter (pre-placement, medical surveillance, fitness-for-duty) and asks what regulatory framework applies. Trigger on phrases like "what does OSHA say about X," "what's the limit for X," "what surveillance is required for X," "does an Army overlay apply," or "what standard covers this job task." Use even when the user only partially specifies the hazard or scenario — the workflow is designed to disambiguate. This skill lives inside an OEM residency Project and assumes familiarity with standard OEM frameworks and regulatory terminology.
---

# OSHA Standard Referencer

A structured regulatory lookup workflow for OEM clinical and administrative practice. Given a workplace hazard, chemical agent, job task, or clinical scenario, this skill walks through the regulatory hierarchy and produces a standardized reference output ready for clinical use.

---

## Core Principle

Do not quote or reproduce full standard text. Synthesize: identify the applicable standard, extract the clinically relevant regulatory requirements, flag conflicts and gaps, and translate into actionable OEM guidance. The goal is a reference block that could anchor a pre-placement note, surveillance protocol, or FFD opinion — not a copy of the CFR.

---

## Step 1 — Identify and Classify the Hazard or Scenario

Before navigating the regulatory hierarchy, clarify what kind of regulatory trigger is at play:

- **Chemical/substance hazard** (e.g., lead, silica, benzene, asbestos, hexavalent chromium, cadmium, methylene chloride) → likely covered by a substance-specific OSHA standard
- **Physical hazard** (e.g., noise, ionizing radiation, heat, vibration) → check for OSHA physical agent standards; NIOSH/ACGIH guidance often more current
- **Job task or occupational group** (e.g., respirator use, DOT-regulated driver, confined space entry, bloodborne pathogen exposure) → may trigger task-specific or population-specific standards
- **Clinical scenario** (e.g., patient presenting for pre-placement, noise surveillance exam, respirator medical evaluation) → work backward from exam type to identify governing standard(s)

If the hazard or scenario is ambiguous, state the most likely interpretation and proceed — flag the assumption explicitly in the output.

---

## Step 2 — Navigate the Standard Hierarchy

Work top-down. Stop at the first level that provides a specific standard; document all levels that apply.

### Level 1: OSHA Substance-Specific or Task-Specific Standard (29 CFR 1910 / 1926 / 1915)
Check for a specific OSHA standard by name or CAS number. These take precedence and are the most prescriptive.

- **29 CFR 1910** — General Industry
- **29 CFR 1926** — Construction
- **29 CFR 1915** — Shipyard Employment

Common substance-specific standards include (non-exhaustive): Lead (1910.1025 / 1926.62), Asbestos (1910.1001 / 1926.1101), Benzene (1910.1028), Cadmium (1910.1027), Hexavalent Chromium (1910.1026), Methylene Chloride (1910.1052), Formaldehyde (1910.1048), Cotton Dust (1910.1043), Silica (1910.1053 / 1926.1153), Noise (1910.95), Ionizing Radiation (1910.1096), Bloodborne Pathogens (1910.1030), Respiratory Protection (1910.134).

If a specific standard exists → **document it and proceed to extract requirements (Steps 3–5).**

### Level 2: General Duty Clause (Section 5(a)(1) of the OSH Act)
If no specific standard applies, check whether the General Duty Clause (GDC) is implicated — i.e., the hazard is recognized, causing or likely to cause death or serious harm, and a feasible abatement method exists.

The GDC does not generate enforceable PELs or medical surveillance requirements directly, but NIOSH RELs and ACGIH TLVs become the de facto benchmarks for "recognized hazard" determinations. Note this explicitly in the output.

### Level 3: Army-Specific Overlay
After establishing the federal OSHA baseline, check for applicable Army regulatory overlay. See `references/army-overlay.md` for guidance on when and how Army regulations modify the OSHA baseline.

Primary sources:
- **DA Pam 40-503** (Army Industrial Hygiene Program) — the primary Army IH policy document; often establishes more stringent surveillance requirements or additional exam components
- **AR 40-5** (Preventive Medicine) — broad Army PM framework
- **AR 385-10** (Army Safety Program) — safety program requirements that may interact with IH standards
- **Army Directive / MEDCOM Policy** — check for any current directives relevant to the specific hazard

Determine whether the Army overlay **supplements** (adds requirements to) or **supersedes** (replaces or modifies) the OSHA standard. State this explicitly.

---

## Step 3 — Extract Exposure Limits

Pull all three exposure limit values where available. Always present all three; always flag conflicts.

| Limit Type | Issuing Body | Regulatory Status | Typical Primacy in Military OEM |
|---|---|---|---|
| PEL | OSHA | Legally enforceable | Regulatory floor — often outdated |
| REL | NIOSH | Recommended, not enforceable | Often more protective; preferred for clinical guidance |
| TLV | ACGIH | Consensus guideline | Often most current; updated annually |

**Units**: Express in the correct units for the substance — mg/m³, ppm, f/cc (fibers for asbestos/silica), dBA (noise). State the averaging time (TWA, STEL, ceiling).

**Regulatory terminology to use precisely**:
- **TWA (Time-Weighted Average)**: 8-hour unless otherwise specified
- **STEL (Short-Term Exposure Limit)**: typically 15-minute ceiling
- **Ceiling value (C)**: concentration not to be exceeded at any time
- **Action Level (AL)**: typically 50% of PEL; triggers medical surveillance and monitoring requirements before PEL is reached — this is often the more clinically important threshold
- **Excursion limit**: for substances with only a TWA, short-term excursion limits may apply

**Conflict flagging rule**: If the NIOSH REL or ACGIH TLV is more protective (lower) than the OSHA PEL, flag this explicitly with language such as:

> ⚠️ **PEL/REL Conflict**: The OSHA PEL of [X] is less protective than the NIOSH REL of [Y] / ACGIH TLV of [Z]. The OSHA PEL has not been updated since [year]. In a military occupational health context, clinical practice should be guided by the more protective NIOSH REL or ACGIH TLV. DA Pam 40-503 may specify the applicable threshold.

This flag is mandatory whenever the values diverge. Many OSHA PELs date from the 1971 adoption of Walsh-Healey Act standards and are well-known to be less protective than current science supports (e.g., silica, benzene, lead, noise).

---

## Step 4 — Medical Surveillance Requirements

Extract the following for each applicable standard. Where the OSHA standard specifies, follow it exactly. Where Army overlay modifies, document both.

### 4a. Trigger Conditions
What triggers enrollment in the medical surveillance program?

- Exposure at or above the **Action Level** (most substance-specific standards)
- Duration threshold (e.g., ≥30 days/year at or above AL for some standards)
- Job classification triggers (e.g., any employee with potential for occupational bloodborne pathogen exposure)
- Respirator use triggers (1910.134 — any required respirator use triggers medical evaluation)
- Prior diagnosis or abnormal finding

### 4b. Examination Frequency
- Initial/pre-placement exam timing
- Periodic surveillance interval (annual, biennial, per exposure metric, etc.)
- Termination of employment exam if required
- Triggered exams (e.g., after accidental high-dose exposure, symptoms, abnormal lab)

### 4c. Required Exam Components
Be specific. For each standard, list:
- **Targeted history elements** (exposure history, symptom review, relevant medical/occupational history)
- **Physical examination components** (any specific systems, audiometry threshold, spirometry, etc.)
- **Biological monitoring** (blood lead level, ZPP, urinary cadmium, etc.) — note specimen timing requirements where applicable
- **Ancillary testing** (chest imaging — PA/LAT vs. ILO B-read, PFTs, audiogram, EKG, vision)
- **Physician or PLHCP role** — note where standard requires physician specifically vs. PLHCP (licensed health care professional)

### 4d. Written Medical Opinion / Determination
Most substance-specific standards require a written opinion to the employer. Note:
- What information the physician must provide
- What must be kept confidential (diagnosis, test results — typically not disclosed to employer)
- Recordkeeping requirements (OSHA 300 log, 29 CFR 1910.1020 employee medical records)

---

## Step 5 — Medical Removal Protections (MRP)

Not all standards include MRP. Check explicitly. Where MRP exists:

- **MRP trigger**: the clinical or biological finding that requires removal from exposure (e.g., blood lead ≥50 µg/dL for general industry lead standard; elevated audiometric threshold shift)
- **Return-to-work criteria**: what must be achieved before the worker may return to exposure
- **Economic protections**: whether the standard requires maintenance of earnings, seniority, and benefits during removal (lead and cadmium standards include these; most do not)
- **MRP record**: document in medical record; communicate determination to employer without revealing specific findings

If no MRP exists under the applicable standard, state this explicitly so the clinical record is clear.

---

## Step 6 — Clinical Translation

Translate the regulatory findings into practical OEM guidance for the specific exam type at hand. Identify which exam type applies (or ask if ambiguous):

### Pre-Placement Exam
- What baseline measures are required before exposure begins?
- What findings, if any, would constitute a restriction or disqualification — and under what framework? (Note: ADA direct threat analysis applies for federal civilian employees; Army-specific fitness standards may apply for uniformed personnel)
- Are there regulatory-specified baseline measurements (e.g., baseline audiogram within 6 months of first hazardous noise exposure; baseline blood lead before lead exposure)?
- What documentation must go to the employer vs. remain confidential?

### Medical Surveillance (Periodic) Exam
- What is the clinical purpose of this exam under the standard — is it to detect subclinical disease, establish trend data, or identify overexposure?
- Which findings trigger enhanced surveillance frequency, exposure modification, or MRP?
- What is the reporting pathway — written opinion to employer, notification to employee?

### Fitness-for-Duty (FFD) / Return-to-Work Exam
- Does the standard specify FFD criteria, or is this a clinical judgment call?
- If military-specific: note intersection with AR 40-501 (Standards of Medical Fitness) or relevant MOS-specific requirements
- What documentation is required for the record and for the commander/employer?

### Respirator Medical Evaluation (if applicable under 1910.134)
- PLHCP-completed questionnaire review is the minimum; exam is required only if PLHCP determines it necessary or employer requires it
- PAPR vs. negative-pressure APF considerations
- Written recommendation to employer (fit/not fit; any limitations)

---

## Output Format

ALWAYS produce a reference block using this exact template:

---

### 🔷 OSHA Standard Reference: [Hazard / Scenario Name]

**Applicable Standard(s)**
- [Standard name], [CFR citation] ([industry sector])
- [Army overlay if applicable] ([AR/DA Pam citation])

**Exposure Limits**

| Parameter | OSHA PEL | NIOSH REL | ACGIH TLV |
|---|---|---|---|
| TWA | [value + units] | [value + units] | [value + units] |
| STEL / Ceiling | [value or N/A] | [value or N/A] | [value or N/A] |
| Action Level | [value or N/A] | — | — |

> ⚠️ [Flag if PEL is less protective than REL/TLV — mandatory when divergence exists]

**Medical Surveillance Requirements**
- *Trigger*: [condition(s) that enroll a worker in the surveillance program]
- *Frequency*: [initial / periodic / termination / triggered exam intervals]
- *Required components*: [history, physical, biological monitoring, ancillary testing]
- *Written opinion*: [what must be communicated to employer; what must be kept confidential]

**Medical Removal Protections**
- [MRP trigger / return criteria / economic protections — or "No MRP under this standard"]

**Army-Specific Modifications**
- [DA Pam 40-503 or AR overlay — note whether it supplements or supersedes OSHA; or "No Army-specific overlay identified"]

**Clinical Translation — [Exam Type]**
> *What this means for the [pre-placement / surveillance / FFD / respirator] exam:*
- [Actionable guidance on what to do in the clinic, what to document, what to communicate]
- [Flag any ADA, fitness standard, or Army-specific considerations]
- [Note any gaps where regulatory guidance is absent and clinical judgment governs]

---

## Related skills

If the user is deciding how to sample, how to group workers, or whether measured results are acceptable against a limit, hand off to the `exposure-assessment` skill if it is available; this skill supplies the standard, limit and surveillance trigger, and that one handles the sampling and interpretation. The `ih-site-visit` skill covers the walk-through and survey report.

---

## Edge Cases and Flags

**No specific OSHA standard exists**: State this explicitly. Apply GDC framework. Use NIOSH REL and/or ACGIH TLV as the benchmark for "recognized hazard." Note that medical surveillance is not required by regulation but may be indicated clinically or per DA Pam 40-503.

**Multiple overlapping standards**: List all applicable standards. Note which takes primacy (typically the most substance-specific). Apply most protective medical surveillance requirement from any applicable standard.

**Conflicting Army overlay**: If Army overlay conflicts with OSHA standard, note the conflict and flag for supervisory chain or safety officer review. Army policy generally cannot be less protective than OSHA for civilian employees; different rules may apply to uniformed personnel.

**Standard is outdated or under litigation**: Note this if known (e.g., OSHA's 1971 PELs for substances like silica, benzene, and many solvents). Direct clinical practice toward NIOSH REL or ACGIH TLV.

**Exam type unclear**: Ask the user which exam type (pre-placement, periodic surveillance, FFD, respirator evaluation) to tailor the Clinical Translation section. If the scenario makes it obvious, proceed and note the assumption.
