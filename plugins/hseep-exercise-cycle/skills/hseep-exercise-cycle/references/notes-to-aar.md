# From raw notes to a draft AAR/IP

Use when the user pastes or attaches messy material (evaluator notes, hotwash comments, a timeline, sign-in sheets, feedback forms, an email thread) and wants an After-Action Report / Improvement Plan, or an after-action review of a real event such as an outbreak response. This file is the procedure; `evaluation.md` sections 6 to 9 give the doctrine and `assets/aar-ip-template.md` gives the shape.

## Contents
1. Ground rules
2. Procedure
3. Real-event variant (outbreak or incident after-action review)
4. Output
5. Check before handing back

## 1. Ground rules

- **Draft from the notes only.** Every observation traces to a line in the user's material. If something looks like a finding but has no evidence, list it under "Needs evidence" instead of writing it up.
- **Never invent.** Times, counts, names of plans, section numbers and ratings the notes do not give stay as bracketed placeholders, for example `[time not recorded]`.
- **Ratings are the user's call.** Propose P / S / M / U per capability with your reasoning in one line each, and label them "proposed". The evaluation team and Exercise Director confirm them.
- **Roles and organizations, not individuals.** Replace names with roles. If the notes name a person's mistake, rewrite it as a system, plan, training or resource issue, and tell the user you did.
- **Strip sensitive detail.** Do not carry real facility security weaknesses, patient identifiers or personal contact details into the draft. Flag what you left out.
- **Separate three things:** performance findings, exercise-design artificialities (for example a scripted inject that could not play out), and ideas that are not findings.

## 2. Procedure

1. **Inventory the material.** List what you were given (source, author role, time span). Say what is missing (no objectives? no EEGs? no timeline?). Ask for the exercise objectives and capability list if they are not in the notes; everything else hangs on them.
2. **Reconstruct the timeline.** One fact-based sequence: time, event, source. Mark gaps and conflicts between sources. No "why" yet.
3. **Sort every note into one bucket:** strength, area for improvement, exercise-design issue, out of scope, or needs evidence. Keep the source reference next to each.
4. **Group into observations** and write each with the observation template in `evaluation.md` section 7: statement (what happened versus what was expected), analysis and evidence, impact, reference (plan or policy). Merge duplicates; keep one observation per issue.
5. **Link to objectives and capabilities.** Build the synthesis matrix (objective by evidence source) so thin coverage shows. An objective with no evidence is reported as "not observed" with a reason.
6. **Root cause for each area for improvement.** Use the categories in `evaluation.md` section 6 (planning, organization, equipment, training, exercise design). If the cause is not clear from the notes, say so and suggest a method; the `rca` skill, if installed, can run it.
7. **Propose corrective actions.** One or more per area for improvement, each SMART: action, capability element, owner role, start and completion date. Owners and dates the notes do not give are placeholders with a suggested role. Keep recommendations out of the observation text; they go in the Improvement Plan.
8. **Propose capability ratings** (proposed, per above) and fill Table 1.
9. **Assemble** into `assets/aar-ip-template.md`, add an executive summary (purpose, results by objective, top strengths, top gaps), and list open items for the After-Action Meeting.

## 3. Real-event variant (outbreak or incident after-action review)

When the notes are from a real response, not an exercise, keep the AAR/IP structure but change the inputs:

- **Objectives** become the response goals or the plan's expected actions (for example "detect, confirm, notify, control, communicate"). Ask which plan or SOP the response was measured against.
- **Timeline** runs from the first signal: first case or report, recognition, notification of the health authority, confirmation, investigation, control measures, communication to leaders and the public, closure. Time-to-each-milestone is often the most useful table.
- **Compare to the plan:** what the plan or SOP said should happen versus what did.
- **Capabilities** usually map to public health and medical capabilities (surveillance, laboratory, investigation, mitigation, communication). Use the user's framework if they have one.
- **Handling:** a real event involves patient data. Keep the report at aggregate level, no identifiers, small numbers suppressed per the user's agency rule. Note reporting duties still run through the normal channels.
- **Related skills (if installed):** `field-epi-investigation` for the investigation record and case numbers; `cerc-crisis-communicator` for reviewing public messaging; `command-risk-brief` for a brief to leadership from the findings.

## 4. Output

Default to Markdown using `assets/aar-ip-template.md` plus the tracker rows for `assets/corrective-action-tracker.csv`. Produce the official FEMA Word file only if the user asks (see `official-templates.md`).

## 5. Check before handing back

Run the checks in `evaluation.md` section 9, then confirm:
- Every claim has a source line in the notes.
- Every placeholder is visible and listed in "Open items".
- Proposed ratings are labelled proposed.
- No individual names, patient identifiers or sensitive security detail remain.
- You told the user which notes you set aside and why.
