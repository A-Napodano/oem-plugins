# Steps 6–10: Detailed Guidance

Contents: [Step 6 Control now?](#step-6-consider-whether-control-measures-can-be-implemented-now) · [Step 7 Hypotheses](#step-7-develop-and-test-hypotheses) · [Step 8 Systematic studies](#step-8-plan-one-or-more-systematic-studies) · [Step 9 Implement and evaluate](#step-9-implement-and-evaluate-control-and-prevention-measures) · [Step 10 Communicate](#step-10-communicate-findings)

Step 8 covers both planning a study and reading its results; `epi_analysis.py` handles the arithmetic (`attack_rate` for cohort, `case_control` for case-control).

## Step 6. Consider Whether Control Measures can be Implemented Now

**Objective**: Assess whether sufficient information exists to implement preliminary control measures, even before formal hypothesis testing is complete.

**Key principle**: Control measures need not wait for a completed investigation. When etiology and mode of spread are sufficiently known, control should begin immediately. Control measures should be reassessed after Steps 7–9 and modified as evidence accumulates.

### Two Categories of Control Measures

**Category 1 — Directed at the source or agent**:
- Treat or isolate infected persons (reduce reservoir/source)
- Remove or decontaminate contaminated food, water, or environment
- Treat infected animals; remove implicated products from distribution
- Notify regulatory partners (FDA, USDA, state departments of agriculture, etc.)

**Category 2 — Directed at susceptible persons**:
- Administer postexposure prophylaxis (PEP) or chemoprophylaxis
- Vaccinate susceptible populations
- Employ barrier techniques (PPE, masks, hand hygiene)
- Issue public health advisories and guidance

### Control Measure Decision Assessment Template
```
CONTROL MEASURE ASSESSMENT — STEP 6
Date: [DATE]  Investigation: [TITLE]

Current state of knowledge:
  Causative agent known: [YES / SUSPECTED / NO]
  Source identified: [YES / SUSPECTED / NO]
  Mode of transmission known: [YES / SUSPECTED / NO]
  Population at risk defined: [YES / PARTIAL / NO]

Preliminary control measures actionable NOW:
  [ ] Isolate / treat infected persons — [specify]
  [ ] Remove implicated food/water/product — [specify]
  [ ] Postexposure prophylaxis — [population, drug/vaccine, rationale]
  [ ] Public health advisory — [audience, key messages]
  [ ] Regulatory notification — [agency, product/facility]
  [ ] Environmental remediation — [specify]
  [ ] Other: [specify]

Rationale for action (or deferral):
  [State what is known that supports action, or why action is premature]

Regulatory partners notified: [LIST with dates]
Decision: [IMPLEMENT NOW / DEFER — rationale]
Reassessment planned after: [STEP 7 / STEP 8 / STEP 9]
```

---

## Step 7. Develop and Test Hypotheses

**Objective**: Generate specific, testable hypotheses about the agent, source, reservoir, mode of transmission, and risk factors; then test them using analytic epidemiology.

### Sources for Hypothesis Generation (use all applicable)
1. Expert knowledge (field epidemiologists, subject-matter experts, lab colleagues)
2. Descriptive epidemiologic findings from Step 5 (time, place, person)
3. **Open-ended interviews** of individual cases (not structured questionnaires at this stage)
4. Anecdotes and impressions from affected persons and community stakeholders
5. **Outlier cases** — cases with onset at the very beginning or end of the outbreak may reveal clues about the index case or tail of transmission
6. Environmental and laboratory preliminary data
7. Published literature on similar outbreaks

### Hypothesis Structure
Each hypothesis should specify:
- **Agent**: causative pathogen or exposure
- **Source/reservoir**: where the agent originates
- **Route of transmission**: how the agent reaches the host
- **Population at risk**: who is susceptible

### Hypothesis Table Template
```
HYPOTHESIS DEVELOPMENT TABLE
Investigation: [TITLE]  Date: [DATE]

Hypothesis | Agent | Source | Route | Population at Risk | Supporting Evidence | Contradicting Evidence | Priority
-----------|-------|--------|-------|-------------------|---------------------|----------------------|--------
H1:        |       |        |       |                   |                     |                      | HIGH/MED/LOW
H2:        |       |        |       |                   |                     |                      |
H3:        |       |        |       |                   |                     |                      |

Working hypothesis: [STATE THE PRIMARY HYPOTHESIS TO TEST]
```

### Choosing an Analytic Study Design

**Cohort study** — Use when:
- Exposed population is well-defined and enumerable (event attendees, factory workers, classroom)
- You can identify both exposed and unexposed persons
- Denominator data are available
- Calculates: Attack rates, Risk Ratio (RR), attributable risk
- Best for: foodborne outbreaks at defined events, workplace outbreaks

**Case-control study** — Use when:
- Disease is rare OR exposed population cannot be fully enumerated
- Community-based outbreak where denominator is unknown
- Calculates: Odds Ratio (OR) as an approximation of RR
- Best for: community-wide outbreaks, rare diseases, large geographic spread

**Note on case definition for analytic studies**: Narrow the case definition for analytic work to improve specificity — laboratory-confirmed cases preferred to reduce misclassification bias.

### Study Design Recommendation Template
```
ANALYTIC STUDY DESIGN RECOMMENDATION
Investigation: [TITLE]

Recommended design: [COHORT / CASE-CONTROL]
Rationale: [Why this design fits the outbreak context]

If cohort:
  Cohort: [Define the exposed population and how to enumerate them]
  Exposure variables: [List each exposure to test]
  Outcome: [Case definition for analytic study]
  Measure of association: Risk Ratio (RR)

If case-control:
  Cases: [Source; how to identify; N needed]
  Controls: [Source; matching criteria if any; ratio to cases]
  Exposure variables: [List each exposure to test]
  Measure of association: Odds Ratio (OR)

Questionnaire needed: [YES / NO — key domains to cover]
Sample size estimate: [N cases; N controls or exposed/unexposed]
```

---

## Step 8. Plan One or More Systematic Studies

**Objective**: Design and execute one or more rigorous epidemiologic, environmental, or laboratory studies to confirm or refute the working hypothesis and strengthen the evidence base for control measures.

### Study Planning Outline

```
SYSTEMATIC STUDY PROTOCOL
Investigation: [TITLE]  Study #: [1, 2, ...]  Date: [DATE]

Study type: [Epidemiologic cohort / case-control / cross-sectional |
             Environmental sampling | Laboratory analysis]

Research question: [SPECIFIC QUESTION THIS STUDY ANSWERS]

Population:
  Source population: [DESCRIBE]
  Eligibility criteria: [INCLUSION / EXCLUSION]
  Sample size: [N — with brief justification if calculated]

Exposure(s):
  Primary: [EXPOSURE 1]
  Secondary: [EXPOSURE 2, 3, ...]
  Assessment method: [Interview / Record review / Lab test / Environmental sample]
  Questionnaire: [Attached / National Hypothesis Generating Questionnaire / Custom]

Outcome:
  Case definition: [CONFIRMED / PROBABLE / SUSPECTED — as defined in Step 4]
  Ascertainment method: [Lab-confirmed / Interview / Record review]

Analysis plan:
  Bivariate: [Attack rate tables OR 2×2 tables for each exposure]
  Measure of association: [RR with 95% CI / OR with 95% CI]
  Statistical test: [Chi-square / Fisher's exact]
  Confounders to consider: [AGE / SEX / OTHER]
  Multivariable if needed: [Logistic regression / Poisson regression]

Environmental component:
  Samples to collect: [Food / Water / Environmental swabs / Air]
  Chain of custody: [WHO collects, labels, ships, and tests]
  Lab to receive samples: [NAME / CONTACT]

Timeline:
  Data collection: [START DATE] to [END DATE]
  Preliminary analysis: [DATE]

Bradford Hill criteria to assess after results:
  Strength of association, Consistency, Specificity, Temporality,
  Biological gradient, Plausibility, Coherence, Experiment, Analogy
```

### Interpreting Analytic Results

After running `epi_analysis.py` or completing manual calculations (report the exact test the script printed; with small cells it uses Fisher's exact, and when an RR is undefined because no unexposed person was ill, report the two attack rates and the p-value instead):

- **RR > 1 or OR > 1** with 95% CI excluding 1.0 AND p < 0.05: statistically significant positive association
- **RR < 1** (protective): consider whether exposure is a proxy for a protective factor
- **Non-significant result**: does not confirm hypothesis — loop back to Step 7
- **Multiple exposures significant**: consider confounding, multi-vehicle outbreak, or ingredient-level analysis

Always assess statistical significance **alongside biologic plausibility** — do not rely on p-value alone.

---

## Step 9. Implement and Evaluate Control and Prevention Measures

**Objective**: Implement scientifically rational, evidence-based control measures to prevent further morbidity or mortality; evaluate their effectiveness through concurrent active surveillance.

### Control Measure Categories (by transmission target)

**Source-directed measures**:
- Remove or recall implicated food, water, or products
- Treat or isolate infectious individuals
- Cull/treat infected animals
- Decontaminate environments (disinfection, HVAC remediation, well treatment)

**Transmission-directed measures**:
- Enforce standard/contact/droplet/airborne precautions
- Mandate hand hygiene; issue public advisories
- Restrict movement of potentially exposed persons (quarantine if appropriate)
- Require food handler education and health screening

**Host-directed (susceptibility-reducing) measures**:
- Administer postexposure prophylaxis or vaccine
- Issue chemoprophylaxis guidance
- Provide risk communication and behavior change messaging

### SMART Control Implementation Plan Template
```
CONTROL AND PREVENTION IMPLEMENTATION PLAN
Investigation: [TITLE]  Date: [DATE]

Measure | Target Population | Responsible Party | Timeline | Metric for Success
--------|------------------|-------------------|----------|-------------------
[1]     |                  |                   |          |
[2]     |                  |                   |          |
[3]     |                  |                   |          |

Partners notified: [LIST — regulatory, clinical, community, media]
```

### Evaluation Framework (run concurrently with control)

Evaluation should begin **the day control measures are implemented**, not after.

```
EVALUATION FRAMEWORK
Investigation: [TITLE]

Surveillance indicator | Baseline (pre-control) | Target | Current | Trend
----------------------|------------------------|--------|---------|------
New cases per [unit]  |                        |        |         |
Attack rate (overall) |                        |        |         |
Case fatality rate    |                        |        |         |
Hospitalization rate  |                        |        |         |

Active surveillance:
  Method: [Enhanced lab reporting / Active case finding / Sentinel sites]
  Frequency: [DAILY / WEEKLY]
  Responsible: [NAME / AGENCY]

Decision rule for additional action:
  If new cases do not decline within [X days] → loop back to Step 7
  If new cluster emerges in new location → loop back to Step 4
```

---

## Step 10. Communicate Findings

**Objective**: Provide timely, accurate, and actionable communication to local authorities, stakeholders, and the scientific community throughout and at the conclusion of the investigation.

**Key principle**: Communication is required at **multiple points** — not just at the end.

### Communication Timing

| Deliverable | Timing | Audience |
|---|---|---|
| Interim verbal updates | Throughout investigation | Local health dept, requesting authority |
| Preliminary oral briefing | Before leaving the field | Requesting authority + local stakeholders |
| Preliminary written report | Before departing the field | Requesting authority |
| Rapid public health bulletin (e.g., MMWR) | As soon as findings are confirmable | Colleagues / public health community |
| Final detailed report | After all analyses complete | Full distribution |

### Preliminary Oral Briefing Outline
```
PRELIMINARY ORAL BRIEFING OUTLINE
Investigation: [TITLE]  Date: [DATE]  Location: [FIELD SITE]

1. Summary of the outbreak (1–2 sentences)
2. Steps taken and methods used
3. Key findings:
   a. Descriptive epidemiology (time, place, person)
   b. Analytic results (RR or OR with 95% CI for key exposures)
   c. Environmental/laboratory results
4. Working conclusion (confirmed/probable source and agent)
5. Control measures implemented and status
6. Evaluation results to date
7. Recommendations (ongoing actions, needed resources)
8. Remaining uncertainties and open questions
9. Next steps
```

### Written Report Shell (MMWR / Public Health Report Format)
```
[TITLE: Outbreak of [DISEASE/SYNDROME] Associated with [SOURCE] — [LOCATION], [DATE RANGE]]

AUTHORS: [NAME, DEGREE, AFFILIATION]

SUMMARY (≤150 words):
  What is already known about this topic:
  What is added by this report:
  What are the implications for public health practice:

INTRODUCTION:
  Background on the disease/agent
  Notification and investigation trigger
  Objectives of the investigation

METHODS:
  Case definition (confirmed / probable / suspected)
  Case ascertainment and active case finding methods
  Descriptive epidemiology (time, place, person)
  Analytic study design (cohort or case-control)
  Exposure assessment
  Statistical methods (software, measures, CI, p-value thresholds)
  Environmental/laboratory methods
  IRB/ethical considerations

RESULTS:
  Descriptive epidemiology
    N cases (confirmed, probable, suspected)
    Epidemic curve
    Geographic distribution
    Person characteristics (age, sex, occupation, clinical features)
  Analytic results
    Primary exposure: [RR/OR], 95% CI, p-value
    Secondary exposures
    Environmental/lab results
  Control measures implemented

DISCUSSION:
  Summary of findings
  Evidence for source and mode of transmission
  Strengths and limitations
  Bradford Hill criteria assessment
  Comparison with prior literature

PUBLIC HEALTH ACTION:
  Control measures
  Recommendations for prevention
  Ongoing surveillance

ACKNOWLEDGMENTS:

REFERENCES:

FIGURE 1: Epidemic Curve — [TITLE]
TABLE 1: Attack Rate by Exposure — [EXPOSURE]
TABLE 2: Case-Control Results — [EXPOSURE LIST]
```

### Rapid Public Health Bulletin (MMWR EID Format) — abbreviated
```
Early Release / Notes from the Field:

[One-paragraph summary of the outbreak, key findings, and public health action taken]
[1–2 tables or figures]
[Contact information for corresponding author]
```
