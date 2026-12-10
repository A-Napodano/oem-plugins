# Output Templates Reference

Contents: line listing · 2×2 table · attack rate table · case-control table · epidemic curve · incubation · Bradford Hill · preliminary written report

This file contains copy-ready templates for the most common deliverables in a field investigation.
Reference this file whenever generating a formal output for any step.

---

## LINE LISTING TEMPLATE (Step 4)

### Minimum-field line listing (CSV header)
```
Case_ID,Age,Age_Group,Sex,Race_Ethnicity,Occupation,Onset_Date,Diagnosis_Date,
Setting,Exposure_1,Exposure_2,Exposure_3,Symptoms_[1],Symptoms_[2],Symptoms_[3],
Specimen_Collected,Lab_Result,Classification,Hospitalized,Outcome,Notes
```

### Extended foodborne line listing (CSV header)
```
Case_ID,Age,Sex,Meal_Date,Meal_Time,Setting,
Food_A,Food_B,Food_C,Food_D,Food_E,
Onset_Date,Onset_Time,Incubation_Hours,
N_V,D,Abdominal_Cramps,Fever,Other_Sx,
Specimen,Lab_Result,Classification,Outcome
```

**Coding conventions**:
- Exposures: 1=Yes, 0=No, 9=Unknown
- Symptoms: 1=Yes, 0=No, 9=Unknown
- Classification: C=Confirmed, P=Probable, S=Suspected

---

## 2×2 TABLE TEMPLATE (Steps 7–8)

```
                     CASE DEFINITION
                     Ill (Case)    Not Ill (Control)    Total
                    +-----------+-------------------+---------+
Exposed       YES   |     a     |         b         |   a+b   |
                    +-----------+-------------------+---------+
              NO    |     c     |         d         |   c+d   |
                    +-----------+-------------------+---------+
              Total |    a+c    |        b+d         |    N    |
                    +-----------+-------------------+---------+

COHORT STUDY:
  Attack Rate (Exposed)   = a / (a+b) × 100
  Attack Rate (Unexposed) = c / (c+d) × 100
  Risk Ratio (RR)         = [a/(a+b)] / [c/(c+d)]
  Attributable Risk       = AR(exposed) - AR(unexposed)
  Attributable Risk %     = [(AR(exp) - AR(unexp)) / AR(exp)] × 100

CASE-CONTROL STUDY:
  Odds Ratio (OR)         = (a × d) / (b × c)
  95% CI for ln(OR)       = ln(OR) ± 1.96 × sqrt(1/a + 1/b + 1/c + 1/d)

STATISTICAL TEST:
  Chi-square (df=1)       = N(|ad-bc| - N/2)² / [(a+b)(c+d)(a+c)(b+d)]
  Use Fisher's exact if any EXPECTED cell count < 5 (expected = row total × column total / N), not just any observed cell
  epi_analysis.py applies this rule automatically
```

---

## ATTACK RATE TABLE TEMPLATE (Step 5 and 7–8)

```
ATTACK RATE TABLE BY FOOD ITEM / EXPOSURE
Investigation: [TITLE]  Date of Exposure Event: [DATE]

                    ATE / EXPOSED          DID NOT EAT / NOT EXPOSED
Food Item / Exposure  Ill  Well  Total  AR%   Ill  Well  Total  AR%    RR    95% CI    p-value
---------------------+----+-----+------+----+----+-----+-------+----+------+----------+-------
[Item A]             |    |     |      |    |    |     |       |    |      |          |
[Item B]             |    |     |      |    |    |     |       |    |      |          |
[Item C]             |    |     |      |    |    |     |       |    |      |          |
[Item D]             |    |     |      |    |    |     |       |    |      |          |
---------------------+----+-----+------+----+----+-----+-------+----+------+----------+-------
```

---

## CASE-CONTROL EXPOSURE TABLE (Steps 7–8)

```
CASE-CONTROL STUDY RESULTS
Investigation: [TITLE]

                   Cases         Controls
Exposure          N    %    |   N    %    |  OR   95% CI    p-value
-----------------+----+-----+---+----+-----+------+----------+-------
[Exposure A]     |    |     |   |    |     |      |          |
[Exposure B]     |    |     |   |    |     |      |          |
[Exposure C]     |    |     |   |    |     |      |          |
[Exposure D]     |    |     |   |    |     |      |          |
-----------------+----+-----+---+----+-----+------+----------+-------

Matched OR (Mantel-Haenszel): [if matched design]
```

---

## EPIDEMIC CURVE DATA TABLE (Step 5)

```
EPIDEMIC CURVE DATA
Disease: [NAME]  Location: [JURISDICTION]
Date range: [START] to [END]
Time unit: [HOUR / DAY / WEEK]
Suspected incubation period: [RANGE]
Curve type (preliminary): [POINT SOURCE / PROPAGATED / CONTINUOUS / MIXED / UNKNOWN]

Date/Interval  | New Cases | Cumulative | Event Notes
---------------|-----------|------------|------------
               |           |            |
               |           |            |
```

**Curve interpretation guide**:
- Mark the following on the curve (as data allow):
  - Suspected exposure date(s) with arrow
  - Date investigation began
  - Date control measures implemented
  - Any case-finding intensification dates

---

## INCUBATION PERIOD TABLE (Step 5)

```
INCUBATION PERIOD ANALYSIS
Investigation: [TITLE]

(If exposure date/time is known)
Case ID | Exposure Date/Time | Onset Date/Time | Incubation (hours or days)
--------|-------------------|-----------------|---------------------------

Summary:
  N cases with known incubation: [N]
  Minimum incubation: [X]
  Median incubation: [X]
  Mean incubation: [X]
  Maximum incubation: [X]
  2.5th–97.5th percentile: [X–Y]

Implicated agents (by incubation range):
  [Agent 1]: typical range [X–Y] — [CONSISTENT / NOT CONSISTENT]
  [Agent 2]: typical range [X–Y] — [CONSISTENT / NOT CONSISTENT]
```

---

## BRADFORD HILL TENETS ASSESSMENT (Step 8)

Use after analytic study results are available to evaluate causal inference:

```
BRADFORD HILL CRITERIA ASSESSMENT
Investigation: [TITLE]  Exposure: [PRIMARY EXPOSURE]  Outcome: [DISEASE]

Criterion         | Evidence | Supports Causation? | Notes
------------------|----------|--------------------|---------
Strength          | RR/OR = [X] | YES/PARTIAL/NO  |
Consistency       | Replicated in prior outbreaks? | |
Specificity       | Exposure → specific outcome | |
Temporality       | Exposure preceded illness? | |
Biological gradient | Dose-response? | |
Plausibility      | Mechanism known/plausible? | |
Coherence         | Fits lab/epidemiology? | |
Experiment        | Removal of exposure reduces disease? | |
Analogy           | Similar agent-outcome pairs documented? | |

Overall assessment: [STRONG / MODERATE / WEAK] causal evidence
Conclusion: [STATE WHETHER HYPOTHESIS IS SUPPORTED]
```

---

## PRELIMINARY WRITTEN REPORT SHELL (Step 10)

```
PRELIMINARY INVESTIGATION REPORT
[CONFIDENTIAL — FOR OFFICIAL USE ONLY]

Prepared by: [NAME, TITLE, AGENCY]
Date: [DATE]
Report version: PRELIMINARY

TO: [NAME, TITLE — requesting authority]
FROM: [NAME, TITLE — investigating team lead]
RE: Preliminary findings — outbreak of [DISEASE/SYNDROME], [LOCATION]

1. BACKGROUND AND OBJECTIVES
   [2–3 sentences: what triggered the investigation; objective]

2. INVESTIGATION ACTIVITIES
   [Bullet list of steps taken, with dates]

3. KEY FINDINGS
   3a. Descriptive Epidemiology
       Cases: [N confirmed; N probable; N suspected; N deaths]
       Epidemic period: [START to END]
       Attack rate: [% overall; % by group]
       Clinical profile: [key symptoms, severity]
       Geographic distribution: [summary]
   
   3b. Analytic Results
       Primary exposure: [RR or OR, 95% CI, p-value]
       Environmental results: [summary]
       Laboratory results: [summary]

4. WORKING CONCLUSION
   [1–2 sentences: probable source, agent, and mode of transmission]

5. CONTROL MEASURES IMPLEMENTED
   [Bullet list of actions taken, by whom, when]

6. EVALUATION STATUS
   [Incidence trend; active surveillance summary]

7. RECOMMENDATIONS
   [Bullet list — actionable, prioritized]

8. OUTSTANDING QUESTIONS AND NEXT STEPS
   [What remains unknown; planned additional studies]

9. CONTACT INFORMATION
   [Investigating team contact for follow-up]

[ATTACH: Epidemic curve figure; attack rate table; spot map]
```
