---
name: exposure-assessment
description: >
  Plan and interpret an occupational exposure assessment: define similar exposure groups (SEGs), choose
  a sampling strategy, compare results to occupational exposure limits, categorize exposure, decide what
  to do next, and plan biological monitoring. Use after or alongside an industrial hygiene walk-through
  when the user asks how many samples to take, how to group workers, whether results are acceptable,
  how to compare to a PEL, REL or TLV, how to handle non-detects, TWA or STEL calculations, extended
  work shifts, mixtures, BEI or biological monitoring, or how to write up an exposure assessment.
  Trigger on phrases like "exposure assessment," "SEG," "similar exposure group," "sampling strategy,"
  "compare to the TLV," "95th percentile," "GSD," "non-detects," "is this exposure acceptable,"
  "biological monitoring," "BEI," "exposure profile." Has dated reference files for inorganic lead,
  manganese fume and isocyanates (OSHA and NIOSH values, surveillance, sampling methods, first aid).
  Uses the user's own TLVs and BEIs; it never supplies them.
---

# Exposure Assessment

Turns "we walked the shop and there might be a problem" into a defensible exposure decision. It covers the quantitative half of an IH evaluation: who is exposed, how to measure it, what the numbers mean against a limit, and what to do next. It does not replace a qualified industrial hygienist's judgment, and it is a drafting and analysis aid, not official guidance.

Paths below are relative to this skill's folder.

## Files in this skill

- `references/seg-and-sampling.md`: forming SEGs, how many workers and days, working with the lab, sample types, volume and detection limits, measurement error, blanks and labeling, non-detects. Read for Steps 2 and 4.
- `references/interpretation.md`: lognormal statistics, exposure categories, decision logic, TWA, STEL and ceiling, extended shifts, mixtures, skin notations. Read for Step 5.
- `references/hazards/`: one dated, sourced JSON file per hazard (limits, sampling methods, health effects, surveillance, first aid, controls, regulations, gaps). Read `index.json` first, then only the matching file. Covers inorganic lead, manganese fume and isocyanates. Read for Steps 1, 3, 4 and 6.
- `scripts/check_hazards.py`: audits those files and lists entries not checked in a year.
- `references/biological-monitoring.md`: when biological monitoring helps, timing, interpretation, privacy. Read for Step 6.
- `scripts/exposure_stats.py`: the arithmetic. Standard library only. Run it instead of calculating by hand. Subcommands: `stats`, `twa`, `mixture`, `adjust`, `sampsize`, `minvol`, `sae`, `convert`. Quote non-detects in the shell, for example `"<0.05"`.
- `assets/limits-notes-template.md`: where the user records limits from their own references. Keep the filled copy local.
- `assets/exposure-summary-template.md`: the write-up shape.

## Rules that do not bend

1. **Never state any exposure limit from memory as the number to use.** Limits change and a wrong limit makes the whole assessment wrong. A limit comes from one of two places: the user (their book, notes or CFR text), or a `references/hazards/` file for OSHA and NIOSH values. Record **source, edition or date, units, averaging time and notations** next to it. When it comes from a hazard file, give the file's `last_updated`, `review_status` and source link, and ask the user to confirm it; if it was checked more than a year ago, say it is stale. If neither has it, say "limit not provided" and ask. TLVs and BEIs come only from the user. A value the user supplies that differs from the file is a conflict to point out, not to settle silently.
2. **ACGIH material is copyrighted.** Use only the values the user gives you for this assessment. Do not reproduce tables from the user's book, and do not save their notes into any shared or published location. The notes template is for local use only.
3. **Say what is measured and what is assumed.** Every table separates measured results from estimates and assumptions.
4. **The decision belongs to the user and their IH program.** Offer a recommended category and next step with reasons. Where DA Pam 40-503, a unit program or a state rule sets the requirement, theirs overrides this skill.
5. **Keep people out of the data.** Use worker codes. Individual biological monitoring results are medical information: keep them out of IH reports (see Step 6).
6. **Statistics are screening level.** With few samples the numbers are wide. Say so in the output every time.

## Step 1: Intake (infer first, ask little)

Take what the user gave you (an `ih-site-visit` survey log, a hazard list, sample results). State assumptions in one line. You need:

- Agent(s) and the task or process that produces exposure.
- Who works there: job titles, how many, shift length, days per week.
- Existing controls (and where they fall on the hierarchy).
- Existing results, if any: values, units, sample type (personal or area), duration, method, lab, limit of detection, date.
- Which limit the user wants to compare to, and their source for it.

If a hazard walk-through has not been done, suggest `ih-site-visit` first (if installed). Basic characterization comes before sampling.

## Step 2: Similar exposure groups

Group workers who should have the same exposure profile because of the same agent, task, frequency, duration and controls. Use `references/seg-and-sampling.md`. Produce a SEG table: group name, job titles or codes, headcount, tasks, agents, controls, schedule, basis for grouping. Flag any group that looks mixed (very different tasks or locations lumped together); later data can confirm or split it.

## Step 3: Limits

For each agent in each SEG, fill the limit table from what the user supplies and, for OSHA and NIOSH values, from the hazard file if there is one (Rule 1). Carry over its relevant `gaps`, for example state-plan or Army requirements not checked:

| Agent | Limit type (PEL / REL / TLV-TWA / STEL / C) | Value and units | Source and edition | Notations (skin, sensitizer, etc.) | Which applies and why |
|---|---|---|---|---|---|

- When more than one applies, name the **most protective** and say which source governs here. `ih-site-visit` applies the more protective of OSHA and ACGIH under DA Pam 40-503 in Army settings; confirm for the user's setting.
- Ask the user to read the value, the units and any footnote from their book. Ask for the skin and sensitizer notations, ceiling or STEL values, and BEI if biological monitoring is planned. If the user has an agent-specific note on basis (the critical effect), record it.
- For OSHA and NIOSH limits and the medical surveillance triggers, offer `osha-standard-referencer`.
- `assets/limits-notes-template.md` is a ready form for the user's notes.

## Step 4: Sampling strategy

Read `references/seg-and-sampling.md`. Recommend, per SEG: personal sampling of the highest-risk or randomly selected workers, number of workers (`scripts/exposure_stats.py sampsize N`), number of days and shifts, full-shift versus task or short-term sampling, method and analytical lab (the user's lab confirms method, flow rate, limit of detection and quantitation), and field blanks. Check the minimum air volume against the limit of quantitation (`minvol`) and give the SAE for the method (`sae`). Tell the user to contact the laboratory's IH consultant before collecting. Give a simple plan table. Mark sampling of contractor employees as the contractor's responsibility where the user's program says so.

## Step 5: Interpret results

Read `references/interpretation.md`. Run:

```
python3 scripts/exposure_stats.py stats --oel <limit> <result> <result> "<nondetect>" ...
```

Report GM, GSD, estimated 95th percentile, the upper tolerance limit, the exceedance fraction and the category, then classify the SEG as **acceptable**, **unacceptable** or **uncertain** and state the next step: for example collect more data, add controls, reassess on a schedule, or notify the right people and start medical surveillance review. Flag any single result at or above the action level or limit, and any IDLH condition, **immediately**, not only in routine findings. Run `twa`, `mixture` and `adjust` where they apply.

## Step 6: Biological monitoring (only when it adds something)

Read `references/biological-monitoring.md` first. Biological monitoring complements air monitoring; it does not replace it. Use the BEI or other biological limit the user supplies, with its sampling time and determinant. Plan it with the occupational medicine provider, and keep individual results out of the IH report.

## Step 7: Document and set reassessment

Fill `assets/exposure-summary-template.md`: purpose, SEGs, limits table, sampling summary, results table, statistics, category and decision, controls, recommendations, reassessment triggers (process change, new agent, complaint or symptoms, new limit, control failure, results near the limit), and who was notified. Put assumptions and limitations in the report itself.

## Handoffs

- `ih-site-visit`: the walk-through and the IH survey report. This skill supplies the quantitative section.
- `osha-standard-referencer`: OSHA and NIOSH limits, surveillance triggers and medical removal. Do the clinical translation there.
- `rca`: when a result or an exceedance needs a cause analysis.
- `command-risk-brief`: when leaders need a decision brief on a significant exposure.
- `field-epi-investigation`: when the exposure question is tied to a cluster of illness.

## Output style

Lead with the decision and the reason in two or three sentences, then the tables. Put the script output in a table, not a code dump. Always end with a short "assumptions and limits" list and "needs from you" list (missing limits, missing LODs, missing sample details).
