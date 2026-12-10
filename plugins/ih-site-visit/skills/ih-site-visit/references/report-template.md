# Army IH Survey Report Template — ih-site-visit

Use this template when generating the Report Mode .docx output. Follow all section headings, structure,
and formatting conventions exactly. The report must be suitable for distribution to unit commanders,
safety officers, and medical leadership without significant reformatting.

Generate the report using the docx skill (`/mnt/skills/public/docx/SKILL.md`).

---

## DOCUMENT HEADER

```
[CLASSIFICATION: UNCLASSIFIED]

INDUSTRIAL HYGIENE SURVEY REPORT

Facility: [Name and Building Number]
Installation/Garrison: [Name]
Unit/Organization: [Name and UIC]
Survey Date(s): [Date(s)]
Report Date: [Today's Date]
Prepared by: [Name, Credentials (e.g., CPT, SP, CIH-eligible)]
Reviewed by: [IHPM name, credentials, if applicable]
Distribution: [Commander; Safety Officer; OH Program Manager; Preventive Medicine]

Survey Type: [Baseline / Periodic / Follow-up / Complaint-driven]
DOEHRS-IH Shop ID: [Number or "Pending entry"]
Shop Priority Code: [1 / 2 / 3 — per DA Pam 40-503, App D]
```

---

## SECTION 1 — EXECUTIVE SUMMARY (Commander's Brief — 1 page maximum)

Format as a standalone page. Keep to 3–5 short paragraphs or a brief narrative + bullet list.

Structure:
- **Purpose of survey:** One sentence.
- **Facilities and population surveyed:** Brief description.
- **Key findings:** Top 3–5 hazards identified, with RAC codes.
- **Highest-risk items requiring immediate or near-term action:** RAC 1 and RAC 2 items only.
- **Overall assessment:** Brief professional judgment statement.
- **Recommended next steps:** 2–3 top-line actions for the commander.

Do NOT include detailed methodology, full hazard inventory, or regulatory citations in the executive summary.

---

## SECTION 2 — FACILITY AND UNIT IDENTIFICATION

| Field | Data |
|---|---|
| Facility name | |
| Building number | |
| Installation | |
| Unit/Organization | |
| Unit Identification Code (UIC) | |
| Organizational supervisor | |
| Supervisor phone/email | |
| Surveying IH/OEM provider | |
| Number of personnel in surveyed areas | |
| Prior IH survey date (if applicable) | |
| DOEHRS-IH data reviewed | Yes / No / Pending |
| OSHA Form 300 reviewed | Yes / No / N/A |

---

## SECTION 3 — SURVEY SCOPE AND METHODOLOGY

### 3.1 Scope
Describe the areas included in the survey, the operations evaluated, and any areas excluded with rationale.

### 3.2 Methodology
This survey was conducted in accordance with:
- DA Pam 40-503, The Army Industrial Hygiene Program (2 April 2013)
- DOD Industrial Hygiene Exposure Assessment Model (DOD IH EAM)
- 29 CFR 1910, Occupational Safety and Health Standards
- 29 CFR 1960, Basic Program Elements for Federal Employee OSH Programs
- AIHA anticipation-recognition-evaluation-control (AREC) framework

The survey consisted of a qualitative walk-through assessment. [If quantitative sampling was performed,
describe method, equipment, calibration, sampling method, and analysis here. Otherwise state:] No
quantitative exposure sampling was performed during this survey; quantitative assessment needs are
identified in Section 7.

### 3.3 Standards Applied
Occupational exposure limits (OELs) applied in this report follow the priority hierarchy established
in DA Pam 40-503, para 1-8:
1. OSHA PEL (29 CFR 1910 Z-tables) — enforceable for DA civilian workplaces
2. ACGIH TLV — applied when more stringent than OSHA PEL (DA mandate)
3. NIOSH REL — applied when no PEL or TLV exists
Where OSHA and ACGIH limits differ, both are cited and the more protective is flagged.

---

## SECTION 4 — HAZARD INVENTORY TABLE

One row per identified hazard. If no hazards were identified in a category for a given area, include
a row stating "None identified — qualitative assessment only."

| Work Area | Hazard Category | Specific Hazard | Agent/Source | Existing Data | Controls in Place (NIOSH Level) | Control Gap? | Preliminary RAC | Notes |
|---|---|---|---|---|---|---|---|---|
| [Area] | Chemical | [e.g., Lead aerosol] | [Battery grinding] | [BLL data: last date] | [PPE only — gloves, N100] | ⚠️ Yes — PPE-only | 2 | AL monitoring triggered |
| [Area] | Physical — Noise | [Impulse + steady-state] | [Pneumatic tools] | [Dosimetry: XX dBA] | [Eng: none; PPE: HPDs] | ⚠️ Yes — no engineering | 2 | Audiogram enrollment |
| [Area] | Physical — Heat | [Heat stress] | [Engine bay, summer] | [None] | [Admin: water/rest] | Yes — no WBGT monitoring | 3 | WBGT assessment needed |
| [Area] | Biological | [Bloodborne pathogens] | [Fluid contact] | [Exposure plan: current] | [Eng: PPE; Admin: SOP] | No | 3 | HBV vaccine status |
| [Area] | Ergonomic | [Awkward posture — overhead] | [Under-vehicle work] | [MSD log entries: X] | [Admin: none identified] | ⚠️ Yes — no ergonomic program | 3 | Ergonomic eval recommended |
| [Area] | Safety | [Confined space — fuel tank] | [Tank entry ops] | [Permit program: current] | [Permit required space program] | No | See safety officer | |

**Footnote to table:** Chemical and physical hazard OELs are cited in Section 6. Where quantitative data
are unavailable, RAC is based on qualitative professional judgment consistent with DA Pam 40-503, App E,
using worst-case professional estimate of exposure conditions.

---

## SECTION 5 — CONTROLS ASSESSMENT AND NIOSH HIERARCHY GAP ANALYSIS

For each work area, provide a narrative assessment of the control adequacy, organized by NIOSH hierarchy level.

### Format for each work area:

**[Work Area Name]**

*Elimination/Substitution:* [What exists, or "None identified."]

*Engineering Controls:* [Describe LEV, enclosures, interlocks, etc. Note certification/maintenance status.]

*Administrative Controls:* [Describe rotation, time limits, SOPs, HAZCOM training.]

*PPE:* [Describe types, condition, fit-testing status.]

*Control Gaps Identified:*
- [Gap 1 — e.g., "No local exhaust ventilation for solvent degreasing operations. Exposure control
  relies entirely on respirator use (N95), which constitutes a PPE-only control for a significant
  inhalation hazard. Per 29 CFR 1910 and DA Pam 40-503 para 4-8, insufficient funding is not a
  valid reason to defer engineering controls. LEV installation is the priority recommendation."]
- [Gap 2 — etc.]

*Medical Surveillance Recommendation:*
[Agent, standard, and specific elements. E.g., "Lead exposures at or above the OSHA action level
(30 µg/m³) — recommend enrollment in medical surveillance per 29 CFR 1910.1025(j), including
baseline and periodic BLL and ZPP measurements."]

---

## SECTION 6 — RISK PRIORITIZATION MATRIX

For each identified hazard deficiency, calculate and assign a Risk Assessment Code (RAC) per
DA Pam 40-503, Appendix E. See `references/rac-tables.md` for calculation matrices.

Summarize in table format:

| # | Work Area | Hazard | RAC | Basis | Priority Action |
|---|---|---|---|---|---|
| 1 | [Area] | [Lead, PPE-only control] | 2 | HHSC III × IPC B | Install LEV; enroll medical surveillance |
| 2 | [Area] | [Impulse noise, no engineering] | 2 | HHSC II × Mishap B | Noise enclosure evaluation; HPD double protection |
| 3 | [Area] | [Ergonomic — overhead work] | 3 | Severity III × Probability C | Ergonomic evaluation; lift assists |
| 4 | [Area] | [Heat stress, no WBGT] | 3 | Severity III × Probability C | WBGT monitoring; heat illness plan IAW TB MED 507 |
| 5 | [Area] | [Bloodborne pathogens] | 3 | HHSC III × IPC C | Confirm exposure control plan currency; HBV status |

---

## SECTION 7 — QUANTITATIVE ASSESSMENT GAPS

This section distinguishes between qualitative hazard identification (what was done) and quantitative
exposure assessment (what still needs to be done). This distinction is a DA Pam 40-503 requirement.

List each hazard for which quantitative assessment is indicated but not yet completed:

| Hazard | Area | Recommended Assessment | Method | Priority | Regulatory Driver |
|---|---|---|---|---|---|
| Lead aerosol | [Area] | Personal air sampling (breathing zone) | NIOSH 7082 | High | 29 CFR 1910.1025 AL |
| Noise (steady-state + impulse) | [Area] | Full-shift noise dosimetry + SLM | 29 CFR 1910.95, DA Pam 40-501 | High | Army 85 dBA AL |
| CO (indoor vehicle ops) | [Area] | Direct-reading CO monitoring during worst-case ops | NIOSH 6604 | High | ACGIH TLV [from your reference] |
| Formaldehyde | [Area] | Personal air sampling | NIOSH 2016 | Moderate | 29 CFR 1910.1048 AL |
| WBGT / Heat stress | [Area] | WBGT monitoring during summer operations | TB MED 507 | Moderate | TB MED 507 |
| Ergonomic risk factors | [Area] | In-depth ergonomic evaluation | RULA/REBA or equivalent | Moderate | DA Pam 40-21 |

**Statement:** The qualitative findings in this report are based on professional judgment, process review,
and review of available historical data. They do not substitute for quantitative exposure assessment.
Hazards identified qualitatively as potentially significant should be prioritized for quantitative
measurement before conclusive exposure determinations are made.

---

## SECTION 8 — PRIORITIZED RECOMMENDATIONS

List all recommendations from RAC 1 through RAC 5. Format each as an action item.

### Immediate Action (RAC 1) / Within 30 Days (RAC 2)
1. **[Action]:** [Specific recommendation]. Responsible party: [Commander / Safety Officer / DPW / Supervisor].
   Regulatory basis: [Citation]. Target completion: [Timeframe].

### Within 90 Days (RAC 3)
2. [Continue numbering...]

### Within 180 Days (RAC 4)
...

### Ongoing / Program-level (RAC 5)
...

### Standing Recommendations (All Surveyed Areas)
- Ensure all hazard information and this survey report are entered in DOEHRS-IH per DA Pam 40-503, para 2-5.
- Assign shop priority code per DA Pam 40-503, App D, and schedule next survey on master schedule.
- Notify affected workers of survey findings per DA Pam 40-503, App B, Step 7.
- Provide written copy of report to unit supervisor for worker notification.
- Coordinate medical surveillance recommendations with the installation OH program per DA Pam 40-503, para 4-1.

---

## SECTION 9 — FOLLOW-UP ACTION ITEMS

| # | Action | Responsible Party | Target Date | Status |
|---|---|---|---|---|
| 1 | Enter survey data in DOEHRS-IH | IH staff | Within 30 days of survey | Open |
| 2 | Quantitative air sampling — lead | IH/IHPM | [Date] | Open |
| 3 | Noise dosimetry | IH/IHPM | [Date] | Open |
| 4 | Medical surveillance referral — [agent] | OH Program Manager | Within 30 days | Open |
| 5 | Engineering control evaluation — [area] | Commander / DPW | [Date] | Open |
| 6 | Ergonomic evaluation | IH + PT/OT if available | [Date] | Open |
| 7 | WBGT heat stress monitoring plan | Safety Officer / IH | Before summer ops | Open |
| 8 | Re-survey date | IH/IHPM | [Per shop priority] | Scheduled |

---

## SECTION 10 — REFERENCES

- DA Pam 40-503, The Army Industrial Hygiene Program, 2 April 2013
- DOD Industrial Hygiene Exposure Assessment Model, Report 2000-1, January 2000
- [List all applicable 29 CFR citations for identified hazards]
- [List applicable DA Pam, AR, TB MED citations]
- ACGIH TLVs and BEIs, current annual edition
- NIOSH Pocket Guide to Chemical Hazards, current edition
- [Any facility-specific documents reviewed: SDS, prior survey reports, monitoring data]

---

## Formatting Requirements for .docx Output

- Use DA/Army standard memo formatting conventions
- Report title and header: bold, centered
- Section headings: bold, numbered
- Tables: formatted with borders, alternating row shading for readability
- Hazard flags (⚠️): use bold red text or bold black with "WARNING:" prefix — avoid color if uncertain
  about printing
- Page numbers in footer
- Preparer signature block on last page
- "UNCLASSIFIED" header and footer on each page
- Font: Times New Roman 12pt body, 10pt in tables
- Margins: 1 inch all sides
- Executive summary on its own page, labeled "FOR COMMANDER'S USE"
