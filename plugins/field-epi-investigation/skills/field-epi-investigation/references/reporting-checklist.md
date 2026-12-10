# Step 10 reporting checklist: civilian versus military, and hand-offs

Use with `reportable-conditions.md` (what is reportable, how fast, to whom). Time frames for each condition come from that file; do not recall them. Confirm every duty with the health authority that owns the investigation.

## A. Before anything else

- [ ] Is each condition among the cases reportable? Look it up in `reportable-conditions.md` for the jurisdiction and, for service members, the AFRME list.
- [ ] Is the outbreak or cluster itself reportable? The AFRME list has "Outbreak or Disease Cluster" as an immediate event (item 47; definition on page 98 of the AFRME document, in `afrme-case-definitions.md`); Maryland's COMAR table lists "an outbreak of a disease of known or unknown etiology that may be a danger to the public health" as immediate (item 1 in `reportable-conditions.md`, section 2a). Both are separate from reporting each case.
- [ ] Were immediate reports made without waiting for the investigation to finish? Record who, when, how in the state file (`investigation_state.py report`).

## B. Civilian checklist

- [ ] Report each reportable case to the local health department or state health department by the time frame on file (immediate versus within a working day), by the route they specify (the reporting procedure is in COMAR 10.06.01.04, which is not on file; ask the department).
- [ ] Laboratory clinical material to the state public health laboratory where the table says "submit" for that disease.
- [ ] Healthcare facilities: infection prevention and medical director informed; occupational health if staff are affected.
- [ ] The health department decides exclusions, quarantine, isolation and closures; record their instructions and the date.
- [ ] Preliminary findings shared with the health authority first; public statements only through the authority or with its agreement.

## C. Military checklist

- [ ] Report AFRME conditions through DRSi as a Medical Event Report (see `reportable-conditions.md`, section 3); immediate conditions are reported immediately, then updated as results arrive.
- [ ] Notify installation public health or preventive medicine, the medical treatment facility, and the chain of command as their procedures require.
- [ ] Required data elements for the condition: see the "critical reporting elements" in `afrme-case-definitions.md` for that condition.
- [ ] Contact-tracing records and line lists: handle under the rules the unit's public health gives (Privacy Act system of records for contact tracing is named in the Army toolkit).
- [ ] If the condition has an AFRME definition that differs from CDC's (footnote 2 in the list), classify with the AFRME definition for the DRSi report.

## D. When both apply (civilian cases and service members, or an installation inside a state)

- [ ] Assume both reporting routes apply until the two authorities say otherwise; ask whether one report satisfies the other. The files do not say.
- [ ] One agreed case definition and one line list for the combined outbreak, with a named owner; share aggregate data across the boundary and case-level data only as the authorities allow.
- [ ] One agreed schedule of updates to each authority and a single spokesperson for outside audiences.

## E. Communication hand-offs

Offer these when the user needs an audience-specific product; the skills named may not be installed in every setup, so check and say so.

- **Military command audience** (a commander or staff briefing on risk and options): offer to hand off to the `command-risk-brief` skill (a decision or risk brief from an SBAR core: spoken script, one-slide deck, or BLUF memo; it rates risk to mission and readiness and recommends an HPCON or FPCON level); if it is not installed, say so and draft the briefing from the "Preliminary Oral Briefing Outline" in `steps-6-10.md`, leading with the decision needed, the risk, and what is not yet known.
- **Public audience** (press, community, families, a public advisory): offer to hand off to the `cerc-crisis-communicator` skill (the CDC crisis and emergency risk communication framework). Give it the plain facts from the investigation: what happened, who is affected (aggregate), what is being done, what people should do, what is not yet known, and when the next update will come. Public messages should go out only through the health authority or the commander's public affairs staff.
- **Status page for leadership or collaborators** (aggregate counts, steps, decisions, open items): `scripts/investigation_state.py export --audience leadership` (or `collaborators`), from the saved state file; set the bottom line first and read the result before sending.
- **Scientific audience** (a written report or MMWR-style summary): use the shell in `steps-6-10.md`, Step 10.
- In every product, give counts as aggregates, never case-level identifiers, and state limits of the evidence in the same place as the findings.
