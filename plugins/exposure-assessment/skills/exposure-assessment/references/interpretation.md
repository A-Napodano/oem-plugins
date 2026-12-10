# Interpreting exposure results

## Contents
1. Which statistic answers which question
2. Lognormal screening statistics
3. Exposure categories
4. Acceptable, unacceptable, uncertain
5. TWA, STEL and ceiling
6. Extended work schedules
7. Mixtures
8. Skin and other notations
9. Reporting numbers honestly

## 1. Which statistic answers which question

| Question | Use |
|---|---|
| Is one worker's full-shift result over a limit? | That result against the 8-hour TWA limit |
| What does a typical shift look like in this group? | Geometric mean (GM) |
| How variable is exposure? | Geometric standard deviation (GSD) |
| How bad is the high end? | 95th percentile (X0.95) and the share of shifts over the limit |
| Can I be confident the group is under the limit? | Upper tolerance limit (95% confidence the 95th percentile is below it) |
| Long-term (chronic) risk from cumulative dose? | Arithmetic mean, compared to the limit when the limit is a long-term average |

Occupational exposure data are usually close to lognormal, so a few high days sit well above the typical day. Judging a group by its average alone hides those days.

## 2. Lognormal screening statistics

`scripts/exposure_stats.py stats` takes the natural log of the results, then reports GM, GSD, X0.95, an estimated arithmetic mean, an exceedance fraction and a 95/95 upper tolerance limit.

Treat output as **screening**. It assumes results are lognormal, representative and randomly drawn. With small n the intervals are wide: three results cannot show a group is safe. If data are plainly not lognormal (bimodal because of two different processes), split by process first.

## 3. Exposure categories

Rate each SEG by where its X0.95 falls relative to the limit:

| Category | X0.95 relative to limit | Descriptor |
|---|---|---|
| 0 | under 1% | Trivial |
| 1 | under 10% | Highly controlled |
| 2 | 10 to 50% | Well controlled |
| 3 | 50 to 100% | Controlled |
| 4 | over 100% | Poorly controlled |

(The scheme follows the AIHA exposure rating approach. Check your program's version; some collapse or relabel the categories.)

Higher categories need more data, more frequent reassessment and more attention to controls. The script prints the category.

## 4. Acceptable, unacceptable, uncertain

Decide, then state the reason and the next step:

- **Acceptable**: enough good data, X0.95 comfortably under the limit (categories 1 to 2, and category 3 with solid data and stable conditions). Next step: periodic reassessment, maintain controls.
- **Unacceptable**: X0.95 over the limit (category 4), or any result at or above a ceiling, or a short-term limit exceeded. Next step: interim controls now (the hierarchy of controls, with PPE only as a stopgap), notify the people your program requires, review medical surveillance, then resample after changes.
- **Uncertain**: too few data, X0.95 under the limit but the tolerance limit over it, GSD very large, unrepresentative sampling, or a limit not yet confirmed. Next step: collect more data or take a conservative interim action while you do.

Do not call a group acceptable on three results, and do not call it unacceptable on one result without checking sample validity (calibration, blanks, lab flags) first. A single result at or above the limit still gets flagged immediately and acted on while it is being verified.

## 5. TWA, STEL and ceiling

- **TWA** limits are averaged over the stated period (usually 8 hours). Add up concentration times minutes across the shift and divide by the reference period (`scripts/exposure_stats.py twa 0.8:240 0.2:180`). State what you assumed for unsampled time (zero, or the sampled average) and justify it; the script prints both.
- **STEL** is a short-term average (commonly 15 minutes) that must not be exceeded even if the TWA is fine. Needs short samples during the highest-exposure tasks. The limit source states the period.
- **Ceiling (C)** limits are never to be exceeded. Needs direct-reading or very short samples. Do not average a ceiling result into a TWA.
- Take the averaging time, the STEL period and the excursion rules from the user's limit source, not from memory.

## 6. Extended work schedules

Limits assume an 8-hour day and 40-hour week. For long shifts, a reduction factor can adjust the limit (`scripts/exposure_stats.py adjust --hours-day 12 --hours-week 60 --oel <limit>`). The script uses the Brief and Scala model. It is a simplification: it is not suitable for every agent (not for ceiling limits or fast-acting irritants, and agents with long biological half-lives need separate handling). Check what the limit source says about unusual schedules, and tell the user to confirm with their IH program.

## 7. Mixtures

For several agents acting on the same organ or system, the additive index is the sum of each concentration over its limit (`scripts/exposure_stats.py mixture 20:100 5:50`). A sum over 1 means the mixture limit is exceeded. Check the limit source for each agent: some are not additive, some have synergy notes, and independent effects are compared separately.

## 8. Skin and other notations

A skin notation means dermal absorption can add to the dose: air monitoring alone can understate it, and biological monitoring (if a determinant exists) may be the better measure. Sensitizer and carcinogen notations change how low exposure should be kept and which program applies. Record each notation next to the limit and carry it into the recommendations.

## 9. Reporting numbers honestly

- Give units and the averaging time with every number.
- Give n and the date range of the data.
- State the limit used, its source and edition.
- Say "screening-level" wherever the statistics are.
- Never present an estimate (for example the unsampled period) as a measurement.
