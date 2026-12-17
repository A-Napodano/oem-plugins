# Steps 1–5: Detailed Guidance

Contents: [Step 1 Prepare](#step-1-prepare-for-field-work) · [Step 2 Confirm diagnosis](#step-2-confirm-the-diagnosis) · [Step 3 Existence of outbreak](#step-3-determine-the-existence-of-an-outbreak) · [Step 4 Cases](#step-4-identify-and-count-cases) · [Step 5 Time, place, person](#step-5-tabulate-and-orient-the-data-in-terms-of-time-place-and-person)

Copy-ready tables (line listing header, 2×2, attack rates, epidemic curve, incubation) live in `output-templates.md`; this file holds the guidance and the step-specific forms.

## Step 1. Prepare for Field Work

**Objective**: Ensure all administrative, scientific, and operational preparations are complete before field deployment.

> Tune this checklist to the setting (civilian, military, both) and the suspected pathogen with `field-kit-checklist.md`.

### Administrative Checklist
- [ ] Official invitation received from authorized official (Governor, State Epidemiologist, or equivalent)
- [ ] Purpose and scope of investigation agreed upon by all parties
- [ ] Roles and responsibilities of all team members delineated
- [ ] Required official approvals obtained

### Scientific/Technical Checklist
- [ ] Relevant literature reviewed (similar outbreaks, known agents in the area)
- [ ] Preliminary surveillance data and case reports reviewed
- [ ] Data collection instruments prepared (questionnaires, line listing forms)
- [ ] Laboratory colleagues consulted on: types of specimens needed, testing protocols, biosafety level, chain of custody
- [ ] Specimen collection and transport supplies identified

### Operational/Safety Checklist
- [ ] Travel arrangements confirmed
- [ ] Personal protective equipment (PPE) needs assessed
- [ ] Local contacts established (health department, hospital, community leaders)
- [ ] Communication plan established (check-in schedule, reporting chain)
- [ ] Regulatory and ethical approvals assessed (IRB if applicable)

### Output: Step 1 Readiness Summary
```
FIELD INVESTIGATION READINESS ASSESSMENT
Date: [DATE]
Investigation: [WORKING TITLE]
Lead Investigator: [NAME / AGENCY]

Administrative: [COMPLETE / PENDING — list gaps]
Scientific: [COMPLETE / PENDING — list gaps]
Operational: [COMPLETE / PENDING — list gaps]

Authorization: [CONFIRMED — from: NAME, TITLE, DATE]
Decision: [PROCEED TO FIELD / HOLD — reason]
```

---

## Step 2. Confirm the Diagnosis

**Objective**: Verify, to the extent possible, that the problem reported initially is accurately identified; rule out misdiagnosis and laboratory error.

**Key concept — Pseudoepidemic**: An observed increase in positive test results or disease incidence caused by something other than a true increase in disease. Two mechanisms:
1. Real clustering of false infections (e.g., lab specimen contamination)
2. Artifactual clustering of real infections (e.g., changed surveillance procedures)

### Verification Activities (implement as applicable)
1. **Interview affected persons** — collect clinical history, symptom timeline, exposure history
2. **Clinical examination** — when indicated and possible; note signs and severity
3. **Review medical records** — diagnoses, treatments, imaging, labs
4. **Confirm laboratory results**:
   - Review test methodology and reference ranges
   - Check for lab error (repeat testing if needed)
   - Consult laboratory scientists if beyond epidemiologist's expertise
5. **Obtain specimens** — secure existing specimens before disposal for future analysis

### Output: Diagnosis Verification Summary
```
DIAGNOSIS VERIFICATION SUMMARY
Date: [DATE]  Investigation: [TITLE]

Reported Diagnosis: [DIAGNOSIS AS REPORTED]

Clinical Findings:
  Symptoms reported: [LIST — prevalence among initial cases]
  Signs confirmed: [LIST]
  Severity range: [mild / moderate / severe / fatal]

Laboratory Findings:
  Test used: [NAME]
  Lab results: [POSITIVE N=  / NEGATIVE N=  / PENDING N= ]
  Lab method reviewed: [YES/NO — findings]
  Pseudoepidemic ruled out: [YES/NO — rationale]

Working Diagnosis: [CONFIRMED DIAGNOSIS or DIFFERENTIAL]
Additional specimens secured: [YES/NO]
Decision: [PROCEED TO STEP 3 / HOLD — reason]
```

---

## Step 3. Determine the Existence of an Outbreak

**Objective**: Compare current case counts to an expected baseline to confirm a true outbreak (not a surveillance artifact).

**Outbreak definition**: "The occurrence of more cases of disease than expected in a given area or among a specific group of people over a particular period of time."

**Epidemic**: Use this term when cases are clearly many more than usual and distributed across a larger geographic area.

### How to Establish a Baseline
1. **Select comparison timeframe**:
   - Immediately preceding period (e.g., prior 4 weeks)
   - Corresponding period in prior year(s)
   - Multi-year average for the same calendar period
2. **Account for limitations**: incomplete reporting, changing case definitions, seasonal variation, population size changes
3. **Calculate rates when possible**: cases per 1,000 or 100,000 population for both current and comparison periods

> To test whether the count is higher than expected (Poisson test, historical limits, early-warning alerts), run `scripts/outbreak_detection.py`; for current national or state counts as a rough reference, `scripts/fetch_surveillance.py` (`--mode beam` gives monthly isolate counts against the past-two-year average for Salmonella, STEC, Campylobacter, Shigella and Vibrio). Read the output's caveats before stating a conclusion.

### Baseline Comparison Table Template
```
OUTBREAK DETERMINATION TABLE
Disease/Syndrome: [NAME]  Location: [JURISDICTION]
Current period: [START DATE] to [END DATE]

Period            | Cases (N) | Population | Rate per 100K
------------------|-----------|------------|---------------
Current           |           |            |
Comparison Year 1 |           |            |
Comparison Year 2 |           |            |
Historical avg    |           |            |

Observed rate: [X] per 100K
Expected rate: [X] per 100K
Ratio (observed/expected): [X]

Artifacts considered:
  Changed surveillance procedures: [YES/NO — detail]
  Changed diagnostic criteria: [YES/NO — detail]
  Lab error: [YES/NO — detail]

DETERMINATION: [OUTBREAK CONFIRMED / NOT CONFIRMED — rationale]
```

---

## Step 4. Identify and Count Cases

**Objective**: Identify as many true cases as possible (maximize sensitivity) while minimizing inclusion of non-cases (optimize specificity). Create a case definition and begin a systematic line listing.

### Constructing the Case Definition

A case definition has **clinical criteria** plus restrictions on **time**, **place** and, where useful, **person**:
1. **Clinical criteria**: signs, symptoms, and/or laboratory findings
2. **Time criteria**: the epidemic period (start and end dates)
3. **Place criteria**: specific settings where exposure occurred
4. **Person criteria** (when needed): the group affected, such as attendees of one event, residents of one facility, or an age band

Clinical, time and place are always required; add person criteria when the affected group is already clear, because it keeps unrelated background cases out of the count.

**Case classification levels** (always define all three):
- **Confirmed**: meets clinical criteria + laboratory confirmation
- **Probable**: meets clinical criteria + epidemiologic link (no lab)
- **Suspected**: meets some clinical criteria; under investigation

**Strategy**: Start broad (more sensitive) to find as many cases as possible early. Narrow later for analytic studies (Steps 7–8) to improve specificity and reduce false-positive inclusion.

### Case Definition Template
```
WORKING CASE DEFINITION
Investigation: [TITLE]  Date: [DATE]  Version: [1.0]

CONFIRMED CASE:
  A person [clinical criteria: symptoms/signs/lab] AND
  [time criteria: onset/diagnosis between DATE and DATE] AND
  [place criteria: exposure in SETTING / among GROUP]
  WITH laboratory confirmation of [PATHOGEN/TEST]

PROBABLE CASE:
  A person meeting the clinical and time/place criteria above
  WITHOUT laboratory confirmation but with [epidemiologic link]

SUSPECTED CASE:
  A person with [subset of clinical criteria] during the epidemic period
  who is under investigation

Sensitivity priority: [HIGH — broad criteria to find all cases]
Notes: [Any revisions from original case definition; version history]
```

### Building the Line Listing

Minimum required fields for every line listing:

| Field | Notes |
|-------|-------|
| Case ID | De-identified unique identifier |
| Age | In years (or age group if needed) |
| Sex | Male / Female / Unknown |
| Race/Ethnicity | As available |
| Occupation | Especially relevant for occupational outbreaks |
| Date of illness onset | Use symptom onset; if unknown, use diagnosis date |
| Symptoms present | Binary columns per symptom |
| Setting / place of exposure | Address, venue, or geographic unit |
| Exposure(s) of interest | Binary columns per exposure (food items, contacts, etc.) |
| Specimen collected | Y/N |
| Lab result | Positive / Negative / Pending / Not done |
| Case classification | Confirmed / Probable / Suspected |
| Outcome | Recovered / Hospitalized / Died / Unknown |

**Spreadsheet note**: If the user wants an Excel line listing, use the xlsx skill if one is available (otherwise write a CSV). Run `epi_analysis.py --mode summary` for demographic and outcome counts; the CSV header to start from is in `output-templates.md`.

### Active Case Finding Sources
- Public health surveillance databases
- Hospital, laboratory, and ambulatory care records
- Institutional records (school attendance, workplace rosters, event sign-in sheets)
- Special surveys or canvassing
- Media/social media monitoring (supplementary)

---

## Step 5. Tabulate and Orient the Data in Terms of Time, Place, and Person

**Objective**: Transform line listing data into descriptive epidemiology — characterize the outbreak by time, place, and person to generate initial hypotheses.

---

### 5A. TIME — Epidemic Curve

**Purpose**: Visualize temporal distribution of cases; infer mode of transmission and timing of exposure.

**Construction rules**:
- X-axis: units of time (conventionally 1/4 to 1/3 of the known or suspected incubation period)
- Y-axis: number of cases
- Each bar represents one time interval
- Mark key events on the curve (e.g., control measures, dates of known exposures)

**Interpreting curve shape**:

| Shape | Interpretation |
|-------|---------------|
| Sharp rise, rapid decline (bell-shaped) | Point source exposure — single brief common-source event |
| Gradual rise, plateau, gradual decline | Continuous/prolonged common source |
| Successive waves, each ~1 incubation period apart | Propagated (person-to-person) transmission |
| Mixed pattern | Combined source (initial point source, then secondary transmission) |

**Incubation period estimation**:
- If exposure event is known: calculate time from exposure to onset for each case → median, range, and 2.5th–97.5th percentiles
- If agent is unknown: use curve shape and known incubation periods of likely agents to narrow differential

Use the epidemic curve table in `output-templates.md`. For the interval, `epi_analysis.py --mode epicurve --interval-hours N` takes any interval and shows empty intervals, which matter when reading the curve shape.

---

### 5B. PLACE — Spot Map and Geographic Analysis

**Purpose**: Identify geographic clustering; generate hypotheses about exposure location or transmission route.

**Methods**:
- **Spot map**: Plot each case's location at time of onset or likely exposure (residence, workplace, venue)
- **Attack rate map**: Calculate rates by geographic unit (census tract, ward, building floor) when denominator data available
- **Within-building map**: For institutional outbreaks — map by room, unit, or floor

**Spot Map Legend Template**:
```
SPOT MAP DATA
Investigation: [TITLE]  Date: [DATE]

Case ID | Lat/Long (or address) | Classification | Date of Onset | Notes
--------|----------------------|----------------|---------------|------
```

**Clustering assessment**:
- Note any spatial clustering (within a building, along a water distribution line, within a neighborhood)
- Compare attack rates across geographic units if denominator available

---

### 5C. PERSON — Descriptive Tables and Attack Rates

**Purpose**: Characterize who is affected; identify high-risk groups and potential risk factors.

**Demographic summary** (always generate):
- Age distribution (mean, median, range; use age groups as appropriate)
- Sex distribution (N and %)
- Race/ethnicity (N and %)
- Occupation (N and %) — key for occupational/environmental outbreaks

**Attack rate by group** (generate when denominator available):

```
ATTACK RATE TABLE — BY PERSON CHARACTERISTIC
Investigation: [TITLE]

Characteristic | Cases (N) | Total in Group | Attack Rate (%) | Notes
--------------|-----------|----------------|-----------------|------
Sex: Male     |           |                |                 |
Sex: Female   |           |                |                 |
Age < 18      |           |                |                 |
Age 18–64     |           |                |                 |
Age ≥ 65      |           |                |                 |
[Other]       |           |                |                 |
```

**Symptom frequency table**:
```
CLINICAL FEATURES
Symptom / Sign | Cases with feature (N) | % of all cases
--------------|------------------------|---------------
[Symptom 1]   |                        |
[Symptom 2]   |                        |
```

**Denominator data sources** (for attack rate calculation):
- Event registration lists (meals served, attendees, students enrolled)
- Payroll or roster data
- Census data for community outbreaks
- Vaccination registries

**Run `epi_analysis.py`** to compute attack rates and generate summary tables from a line listing CSV.
