# Similar exposure groups and sampling

## Contents
1. Forming SEGs
2. Checking a SEG
3. How many workers
4. How many samples and when
5. Random versus worst-case
6. Sample types and methods
7. Non-detects
8. Quality

## 1. Forming SEGs

A similar exposure group is a set of workers expected to have the same exposure profile for an agent, because they do similar work, with similar frequency, with the same materials, in the same way and place. Start by grouping on:

- **Task and process** (what they do, with what).
- **Location and environment** (same room, bay, ventilation, outdoor versus indoor).
- **Agent and form** (chemical, mixture, particle or vapor, how it is generated).
- **Frequency and duration** (hours per day, days per week, task share of the shift).
- **Controls and PPE** (local exhaust, enclosure, respirator use).

Group by job title only when titles really match tasks. Titles often hide very different exposures (the "mechanic" who only does paperwork). Use observation and worker interviews, not the roster.

A worker may belong to different SEGs for different agents.

## 2. Checking a SEG

After data exist, test the grouping:

- **Spread.** A GSD above about 3 is a commonly used flag that the group is poorly defined or that exposure varies widely day to day. It is a prompt to look, not a proof.
- **Between-worker differences.** If one worker's results sit well above the rest, ask why (task, habit, location, control not used) and consider splitting.
- **Day-to-day variation.** Large swings may reflect production cycles; sample across them.

Split, merge, or keep the group and note why.

## 3. How many workers

If the SEG is small, sample all of them. For larger groups use the chance of missing the highest-exposed workers:

```
python3 scripts/exposure_stats.py sampsize 20
```

This gives the number of randomly chosen workers that gives 90% confidence of including at least one of the top 10% (adjust with `--top` and `--confidence`). Small groups need most or all workers sampled.

## 4. How many samples and when

- Aim for **6 or more** results per SEG and agent before drawing a statistical conclusion; fewer is preliminary. More are needed when the GSD is large or results are near the limit.
- Spread samples over **different days, shifts, workers and production conditions**, including the busiest. One good day is not a profile.
- Include the task times that matter. For agents with a short-term limit (STEL or ceiling) add task-based or short-duration samples.
- Repeat after any process, control or staffing change.

## 5. Random versus worst-case

- **Random sampling** of workers and days supports estimating the group's distribution and a 95th percentile. Use it for routine compliance and SEG characterization.
- **Worst-case (maximum-risk) sampling** targets the worker and day expected to be highest. It is efficient for a first look: if the worst case is well below the limit, the rest of the group is likely lower too. It cannot give a distribution, so say which approach produced the data.

## 6. Sample types and methods

- **Personal** samples in the breathing zone represent a worker's inhaled exposure and are what limits are compared against. **Area** samples help find sources and evaluate controls but are not a substitute.
- Use a **validated method** (for example from NIOSH or OSHA method collections) with an accredited laboratory. Ask the lab for the method, the sampler and flow rate, the limit of detection (LOD) and quantitation (LOQ), the reporting units, and what field blanks and media they need. Do not guess flow rates or media from memory.
- Noise, heat and ionizing radiation use direct-reading or dosimetry methods and their own criteria; handle them under their own programs.
- Record for every sample: worker code, SEG, date, start and stop times, task, controls in use, pump calibration before and after, sample ID, lab ID.

## 7. Non-detects

A "less than the LOD" result is real information: the value is somewhere below the LOD.

- If all results are non-detects, report them as below the LOD and compare the **LOD itself** to the limit. If the LOD is not well below the limit, the method was not sensitive enough: resample with a more sensitive method or longer sample time.
- With some non-detects, the script substitutes LOD divided by the square root of 2 (GSD under 3) or by 2 (more skewed). This is a screening convention. For a final report with many non-detects, ask the IH for a regression-on-order-statistics or maximum-likelihood method.
- Never treat a non-detect as zero.

## 8. Quality

- Check calibration records, blanks, chain of custody, holding times and lab flags before using a result.
- If a sample was invalid (pump failure, overloaded media), exclude it and say so.
- Keep raw data and the lab report with the assessment.
