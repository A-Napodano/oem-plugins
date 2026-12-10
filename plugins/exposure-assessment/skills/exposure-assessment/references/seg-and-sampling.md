# Similar exposure groups and sampling

## Contents
1. Forming SEGs
2. Checking a SEG
3. How many workers
4. How many samples and when
5. Random versus worst-case
6. Talk to the laboratory first
7. Sample types and methods
8. Sampling volume, detection limits and measurement error
9. Non-detects
10. Quality control
11. Sources

Sections 6 to 10 draw on the DCPH-A *Industrial Hygiene Sample Analysis Guide* (see Sources). Analyte-by-analyte media, flow rates and volumes are not reproduced here because they change; use the laboratory's current procedure list.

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
- The number of samples for compliance monitoring should rest on a statistical evaluation of the exposure. The DCPH-A guide points to the NIOSH *Occupational Exposure Sampling Strategy Manual* (1977) and the AIHA *A Strategy for Assessing and Managing Occupational Exposures* (2006) for the statistics of sampling strategy.
- Sampling during sanding, grinding and similar operations can load a filter in minutes; plan shorter samples or a lower total volume rather than risk overload.

## 5. Random versus worst-case

- **Random sampling** of workers and days supports estimating the group's distribution and a 95th percentile. Use it for routine compliance and SEG characterization.
- **Worst-case (maximum-risk) sampling** targets the worker and day expected to be highest. It is efficient for a first look: if the worst case is well below the limit, the rest of the group is likely lower too. It cannot give a distribution, so say which approach produced the data.

## 6. Talk to the laboratory first

Contact the laboratory's industrial hygiene consultant **before** you collect, from the first planning step through the final report. Settle:

- Which analytes and methods fit the project, and whether the lab offers them.
- The sampler, flow rate and air volume recommended for each analyte (from the lab's procedure list).
- Special collection, handling and shipping requirements, and whether analytes can share one sampler.
- The lab's limit of quantitation (LOQ) and analytical coefficient of variation for your method.
- **Turnaround.** Routine priority is the default; faster turnaround needs advance approval and a justification tied to an immediate worker health threat or a work stoppage, and a short holding time alone is not enough. Plan routine work around the standard turnaround.
- Whether any samples are known or suspected to hold hazardous chemical or biological material. Tell the lab before shipping and mark the samples and paperwork.

## 7. Sample types and methods

- **Personal** samples in the breathing zone represent a worker's inhaled exposure and are what limits are compared against. **Area** samples help find sources and evaluate controls but are not a substitute.
- Use a **validated method** (NIOSH, OSHA, EPA, ASTM, or the media manufacturer's method) with an accredited laboratory. Do not guess media or flow rates from memory.
- **Filters** collect dusts, fumes, mists and aerosols. Choose the collection device for the size fraction the limit names: inhalable, thoracic or respirable (the three ACGIH particle-size criteria have 50% cut points of about 100, 10 and 4 micrometers). A cassette, cyclone or inhalable sampler is chosen to match. For metals and oil mist, use a flow rate that meets the minimum recommended volume, and prevent overload.
- **Solid sorbent tubes** collect gases and vapors. The tube has a front section and a backup section, and the lab analyzes them separately to detect **breakthrough** into the backup. High humidity with high temperature, or very high humidity at normal temperature, lowers sorbent capacity; when conditions are like that, do not exceed about half the recommended maximum volume.
- **Passive monitors (badges)** collect by diffusion with no pump. Follow the manufacturer's manual and record the make, model, series and serial number so the right uptake rate is used. They are meant for full-shift sampling of gases and vapors, usually not for ceiling or short-term sampling, and not for unknown organic vapors. Dust can coat the membrane, high humidity can bias organic vapor badges low, a torn membrane or a covered face invalidates the sample, and some need a minimum air movement across the membrane.
- **Wipe samples** estimate surface contamination (metals, pesticides, explosives, hazardous drugs). Use a template of known area made of material that will not contaminate the sample, the media specified for the analyte, and a validated procedure. Wipe results show contamination, not inhaled exposure, so say what question they answer.
- **Multiple analytes on one sampler** can interfere or overload it; ask the lab before combining.
- **Fiber counts (asbestos by phase contrast microscopy)** need the sampling time and flow chosen so the filter ends with an optimal fiber density. This has its own formulas and loading limits; get the details from the lab's guidance and the method.
- Noise, heat and ionizing radiation use direct-reading or dosimetry methods and their own criteria under their own programs.
- Record for every sample: worker code, SEG, date, start and stop times, task, controls in use, pump calibration before and after, sample ID, lab ID.

## 8. Sampling volume, detection limits and measurement error

**Target the right concentration range.** Recommended flow rates and volumes are set so that, under normal conditions, the result is accurate, the LOQ can be met, breakthrough is unlikely, and the final concentration usually lands between about 0.1 and 2 times the limit. Use the recommended parameters whenever possible.

**Departures need a reason and an approved plan.** Go to the low end of the recommended volume range when you expect a high concentration or are sampling in a dusty area (to avoid overload). Go to the high end when you expect the level to be much lower than the limit. Higher than recommended volumes risk breakthrough or overload and should come from an approved sampling plan.

**Make sure the LOQ is low enough.** The sampling plan should give a volume such that the concentration LOQ is about one-tenth of the exposure limit. The minimum volume for the expected exposure is:

```
minimum volume (L) = LOQ (ug) / ( limit (mg/m3) x F )
```

where F is your estimate of the work-area level as a fraction of the limit (0.1 for 10%). Run it with `scripts/exposure_stats.py minvol --loq <ug> --oel <mg/m3> --fraction <F>`. If the volume you need is above the sampler's maximum, use a more sensitive method or a different approach, do not just pump longer.

**Measurement error.** The sum of absolute error (SAE) combines analytical and pump variability: `sqrt(CVa^2 + CVp^2) x 1.645`. The lab supplies the analytical CV for your method; the person collecting is responsible for the pump CV (use 0.05 if you don't know it). `scripts/exposure_stats.py sae --cv-analytical <CVa> --result <value> --oel <limit>` prints the SAE and where a single result sits against the limit once the error is applied. Confirm with your program how SAE is used for compliance decisions.

**Element to compound.** When a lab reports an element but the limit is for a compound, convert with the molecular weight ratio: result as compound equals reported result times (compound MW divided by element MW). `scripts/exposure_stats.py convert` does it. Check which form the limit applies to.

## 9. Non-detects

A "less than the LOD or LOQ" result is real information: the value is somewhere below that limit.

- If all results are non-detects, report them as below the detection limit and compare the **limit of quantitation itself** to the exposure limit. If it is not well below the limit, the method was not sensitive enough: resample with a more sensitive method or a larger volume (within the sampler's capacity).
- With some non-detects, the script substitutes the detection limit divided by the square root of 2 (GSD under 3) or by 2 (more skewed). This is a screening convention. For a final report with many non-detects, ask the IH for a regression-on-order-statistics or maximum-likelihood method.
- Never treat a non-detect as zero.

## 10. Quality control

- **Field blanks.** Required for each sample set and for every type of collection media. Same lot as the samplers you used, and one set per lot if you used more than one lot. Open it briefly in the sampling area, reseal it at once, draw no air through it, and record a sampling time of 0 minutes. Submit at least one field blank for every 10 samples in a set, or any fraction of 10, even if the set has a single sample.
- **Media blanks.** New, unopened samplers from the same lot, sent to the lab with the exposed samplers; the lab opens them. At least one is required in addition to the field blanks, and some methods need more, so read the method.
- **Labeling.** Give every sample a unique ID (the lab's limit is 15 characters), number consecutively, mark samples, field blanks and media blanks so they can't be confused, and make the label match the paperwork exactly. Include the date, and the sample time or volume where applicable. Use permanent waterproof ink.
- **Calibration and validity.** Check pump calibration records, chain of custody, holding times and lab flags before using a result. Exclude invalid samples (pump failure, overloaded media, torn badge) and say so.
- **Rejection.** The lab can reject a sample that fails its acceptance criteria and will contact you; the report is qualified if a questionable sample is run. Ask before shipping if you are unsure.
- Keep raw data and the lab report with the assessment.

## 11. Sources

- Defense Centers for Public Health–Aberdeen, Laboratory Sciences. *Industrial Hygiene Sample Analysis Guide*, Technical Guide 141. The copy used here is dated October 2026 and states it is published on the DCPH-A public website. An earlier posting is at [ph.health.mil](https://ph.health.mil/PHC%20Resource%20Library/ls-lsm-tg141-sample-analysis-guide.pdf). Check the current edition: this skill paraphrases it and is not a substitute for it. Its Appendix B procedure list has the analyte-specific media, flow rates, volumes and shipping rules.
- NIOSH. *Occupational Exposure Sampling Strategy Manual* (1977); AIHA. *A Strategy for Assessing and Managing Occupational Exposures* (2006), both cited by the guide for sampling statistics.
