# From evaluation notes to a draft AAR/IP

Use when the user has an **exercise** behind them and gives you its raw evaluation material (evaluator observation logs or filled EEGs, controller notes, hotwash comments, participant feedback forms, the MSEL or event log, a timeline) and wants a draft After-Action Report / Improvement Plan, or wants to turn findings into program improvement. This is the working procedure; `evaluation.md` sections 6 to 9 give the doctrine, `assets/aar-ip-template.md` the shape, and `improvement-planning.md` the program-side follow-through.

Scope: exercises evaluated against objectives, capability targets and critical tasks. If the user wants a review of a real event, say this procedure is built for exercises and offer to adapt it only if they ask.

## Contents
1. Ground rules
2. Inputs and what each is good for
3. Procedure
4. Bridge to program improvement
5. Check before handing back

## 1. Ground rules

- **Evaluate against the exercise, not against opinion.** Every observation compares what happened to what the plan, procedure or capability target says should happen, for a stated objective. A note that cannot be tied to an objective or critical task goes to "unlinked".
- **Draft from the notes only.** Every observation traces to a line in the user's material. A finding with no evidence goes under "Needs evidence". Times, counts, plan names and section numbers the notes do not give stay as bracketed placeholders.
- **Ratings are the evaluation team's call.** Propose P / S / M / U per capability, one line of reasoning each, labelled "proposed".
- **Roles and organizations, not individuals.** Rewrite a person-focused note as a plan, training, resource, organization or exercise-design issue, and tell the user you did.
- **Separate performance findings from exercise-design issues.** An inject that could not play, a missing prop, a scenario artificiality or a controller error is an exercise-design issue, not a capability gap. List those for the next design cycle.
- **Strengths are findings.** Write them up with the same evidence standard.
- **Protect sensitive detail.** Leave real facility security weaknesses, personal identifiers and contact details out of the draft, flag what you left out, and apply the user's protective marking.

## 2. Inputs and what each is good for

| Input | Use it for | Watch for |
|---|---|---|
| Exercise objectives, capability targets, critical tasks, EEGs | The yardstick for every observation | Missing: ask for them first; everything hangs on them |
| Evaluator observation logs, filled EEGs | Primary evidence (who, what, when, vs. the plan) | Opinion without a plan reference; unlabelled times |
| MSEL or event log | Whether each inject occurred, when, and what the response was | Injects that were skipped or changed on the fly |
| Controller and facilitator notes | Why an inject was adapted; artificialities | Mixing design issues with performance |
| Hotwash notes | Participant perceptions; leads | Feelings are leads, not findings, until supported |
| Participant feedback forms | Training, plan-familiarity and exercise-quality themes | Small or self-selected responses |
| Sign-in sheets, roster | Who participated (for the participants appendix) | Names: use organizations and roles in the report |

## 3. Procedure

1. **Inventory.** List what you were given (type, source role, time span) and what is missing. If EEGs or capability targets are missing, ask for the objectives and capabilities, then proceed on stated assumptions.
2. **Event reconstruction.** Build one fact-based timeline: time, inject or event, what players did, source. Mark gaps and conflicts between sources. Do not ask "why" yet.
3. **Sort every note into one bucket:** strength, area for improvement, exercise-design issue, unlinked, or needs evidence. Keep the source reference beside each.
4. **Write observations** with the template in `evaluation.md` section 7: title, objective / capability / critical task, strength or area for improvement, statement (what happened versus what was expected), analysis and evidence, impact, reference (plan, policy, procedure), root cause. Merge duplicates. Keep recommendations out of the observation text.
5. **Synthesis matrix.** Objective by evidence source, so thin coverage shows. An objective with no evidence is reported as "not exercised or not observed" with the reason.
6. **Capability performance.** For each capability target, judge whether critical tasks were met, and propose P / S / M / U for Table 1.
7. **Root cause for each area for improvement** using the categories in `evaluation.md` section 6 (planning, organization, equipment, training, exercise). If the notes do not support a cause, say so and suggest the method to use; the `rca` skill, if installed, can run it.
8. **Corrective actions.** One or more per area for improvement, each SMART: the action, the capability element it strengthens, a primary responsible organization and POC (role), start date, completion date. Owners and dates not in the notes are placeholders with a suggested role. These go in the Improvement Plan appendix.
9. **Assemble** into `assets/aar-ip-template.md`, add the executive summary (purpose, results by objective, top strengths, top gaps), list exercise-design issues separately, and list "Open items for the After-Action Meeting" (unconfirmed ratings, missing owners and dates, evidence gaps).

## 4. Bridge to program improvement

The AAR/IP is the start of improvement, not the end. After the After-Action Meeting confirms findings, carry them forward using `improvement-planning.md`:

- **Tracker.** Create one row per corrective action in `assets/corrective-action-tracker.csv` (ID, related observation, priority, status, interim milestones, validation method). Prioritize by consequence to mission and by whether the gap blocks other capabilities.
- **Ownership and cadence.** Name an accountable owner for the whole plan, set a review cadence, and decide what gets escalated and to whom if a date slips.
- **Validation.** Define how each action will be shown to work (a later drill, a tabletop on the same objective, an observed real event, a document review with evidence). An action is closed on evidence of validation, not when the work is completed.
- **Trends.** Compare against prior AARs: a recurring finding points to a deeper cause (a plan owner without authority, training that is not reaching the right people). Say so in the executive summary.
- **Feed the Integrated Preparedness Plan.** List the findings that should change program priorities, the training and exercise schedule, and resource requests, and the exercise-design lessons for the next design cycle.
- **Offer** the corrective action tracker rows, a one-page brief of top findings for leadership (and `command-risk-brief` for a commander, if installed), and a draft of the next exercise's objectives that test the open actions.

## 5. Check before handing back

Run the checks in `evaluation.md` section 9, then confirm:
- Every observation ties to an objective and capability and traces to a source line.
- Every placeholder is visible and listed under open items.
- Ratings are labelled proposed.
- Exercise-design issues are separate from performance findings.
- Every area for improvement has at least one SMART corrective action with a role as owner.
- No individual names, personal identifiers or sensitive security detail remain.
- You told the user what you set aside and why.
