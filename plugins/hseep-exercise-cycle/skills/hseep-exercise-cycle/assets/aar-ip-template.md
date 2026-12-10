# After-Action Report / Improvement Plan: working draft

A Markdown working version that mirrors the **official FEMA HSEEP 2020 AAR/IP** (`assets/fema-official/AAR-IP_HSEEP_Template_2020_508.docx`). Draft content here with the user. Produce the official Word file with `scripts/fema_docx.py aar` only if the user explicitly asks for it (see `references/official-templates.md`). The official template says users may add sections; an executive summary is a common addition. Use roles and organizations, not individuals' names. Apply the organization's protective marking.

## Cover

Exercise name (must match the document header), "After-Action Report/Improvement Plan", report date.

## Exercise Overview (table)

| Field | Content |
|---|---|
| Exercise Name | Formal name |
| Exercise Dates | Start and end |
| Scope | "This exercise is a [type], planned for [duration] at [location]. Exercise play is limited to [parameters]." |
| Focus Area(s) | Prevention, Protection, Mitigation, Response and/or Recovery |
| Capabilities | Capabilities exercised |
| Objectives | SMART objectives |
| Threat or Hazard | For example natural/hurricane, technological/radiological release |
| Scenario | 2-3 sentences including scenario impacts |
| Sponsor | Sponsor organization and any grant program |
| Participating Organizations | Summary of number of participants and level (Federal, State, local, Tribal, NGO, international); full list in Appendix B |
| Point of Contact | Name, title, agency, address, phone, email of the exercise director or sponsor |

## Analysis of Capabilities

**Table 1. Summary of Core Capability Performance**

| Objective | Capability | P | S | M | U |
|---|---|---|---|---|---|
| Objective 1 | Capability | | | | |

Mark one rating per row. Ratings: **P** Performed without Challenges, **S** Performed with Some Challenges, **M** Performed with Major Challenges, **U** Unable to be Performed (full definitions are in the EEG template and the official AAR/IP).

Then, for each objective, and each capability aligned to it:

### Objective [n]: [text]
#### [Capability]
**Strengths.** "The [full or partial] capability level can be attributed to the following strengths:"
- Strength 1: observation statement
- Strength 2: ...

**Areas for Improvement.** "The following areas require improvement to achieve the full capability level:"
- **Area for Improvement 1:** a clear statement of the problem or gap. **Do not include a recommendation or corrective action here**; those go in the Improvement Plan.
  - **Reference:** relevant plans, policies, procedures, regulations or laws
  - **Analysis:** root cause analysis or a summary of why the full capability level was not achieved (include the impact)

Writing tips: short and factual; evidence-based (times, counts, plan sections); about systems, plans, training and resources, not people; include strengths; focus on what is critical to the mission or forms a trend.

## Appendix A: Improvement Plan

One row per corrective action (an area for improvement may have several). **Official columns, in order:**

| Capability | Issue/Area for Improvement | Corrective Action | Capability Element | Primary Responsible Organization | Organization POC | Start Date | Completion Date |
|---|---|---|---|---|---|---|---|
| Capability 1: name | 1. area for improvement | Corrective action 1 | | | | | |

Closing line: "This IP is developed specifically for [Organization or Jurisdiction] as a result of [Exercise Name] conducted on [date of exercise]."

Track status, priority and validation in `assets/corrective-action-tracker.csv` (official columns plus tracking fields). Each corrective action should be SMART with an owner and date.

## Appendix B: Exercise Participants

Participating organizations grouped by level: Federal; State; each jurisdiction. Delete if not required.

## Optional additions

Executive summary (purpose, objective results, top strengths and gaps), participant feedback summary, scenario timeline or MSEL summary (restricted distribution), acronyms.

## Review workflow

1. Evaluation team drafts the AAR/IP. 2. Exercise Director distributes to participating organizations. 3. Senior leaders or designees confirm observations. 4. After-Action Meeting: consensus on findings, corrective actions, owners and dates. 5. Finalize, distribute, track to completion.
