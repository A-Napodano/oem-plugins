# Risk Assessment Code (RAC) Tables — DA Pam 40-503, Appendix E

These tables are reproduced from DA Pam 40-503 (2 April 2013) Appendix E for use in RAC calculation
during Report Mode. Three methods apply to different hazard types.

---

## RAC Summary

| RAC | Category | General Action |
|---|---|---|
| 1 | Critical | Immediate action/work stoppage if IDLH or immediately hazardous; abatement ASAP |
| 2 | Serious | Abatement within 30 days |
| 3 | Moderate | Abatement within 90 days |
| 4 | Minor | Abatement within 180 days |
| 5 | Negligible | Track; address in normal program cycle |

The lower the RAC number, the higher the priority.

---

## Method 1 — Health RAC (Chemical, Biological, Physical Agents)

### Step 1: Calculate Health Hazard Severity Category (HHSC)

**Table E-1: Exposure Points (EP) — Based on Exposure Conditions**

| Alternate Exposure Route Present? | < Action Level | Occasionally > AL, Always < OEL | > Action Level < OEL | > OEL |
|---|---|---|---|---|
| No | 0 | 3 | 5 | 7 |
| Yes (skin absorption, ingestion, etc.) | 1–2 | 4 | 6 | 8 |

*Note: "Action level" is generally 50% of OEL per 29 CFR 1910 standards.*

**Table E-2: Medical Effects Points**

| Medical Effect | Points |
|---|---|
| No medical effect (nuisance noise, nuisance odor) | 0 |
| Temporary reversible illness requiring supportive treatment (eye irritation, sore throat) | 1–2 |
| Temporary reversible illness with limited disability period (metal fume fever) | 3–4 |
| Permanent, non-severe illness or loss of capacity (permanent hearing loss) | 5–6 |
| Permanent, severe, disabling, irreversible illness or death (asbestosis, lung cancer) | 7–8 |

**Table E-3: HHSC Determination (EP + Medical Effects Points)**

| Total Points | HHSC |
|---|---|
| 13–17 | I |
| 9–12 | II |
| 5–8 | III |
| 0–4 | IV |

### Step 2: Calculate Illness Probability Category (IPC)

**Table E-4: Duration of Exposure Points**

| Exposure Type | 1–8 hr/week | > 8 hr/wk (not continuous) | Continuous |
|---|---|---|---|
| Irregular, intermittent | 1–2 | 4–6 | N/A |
| Regular, periodic | 2–3 | 5–7 | 8 |

**Table E-5: Number of Exposed Personnel Points**

| # Exposed Workers | Points |
|---|---|
| < 5 | 1–2 |
| 5–9 | 3–4 |
| 10–49 | 5–6 |
| > 49 | 7–8 |

**Table E-6: IPC Determination (Duration + Personnel Points)**

| Total Points | IPC |
|---|---|
| 14–16 | A |
| 10–13 | B |
| 5–9 | C |
| < 5 | D |

### Step 3: Determine Health RAC

**Table E-7: Health RAC Matrix (HHSC × IPC)**

| HHSC \ IPC | A | B | C | D |
|---|---|---|---|---|
| I | 1 | 1 | 2 | 3 |
| II | 1 | 2 | 3 | 4 |
| III | 2 | 3 | 4 | 5 |
| IV | 3 | 4 | 5 | 5 |

---

## Method 2 — Safety and Ergonomic RAC

### Step 1: Determine Hazard Severity (Roman numeral)

| Category | Description |
|---|---|
| I | Death, permanent total disability, or loss of facility/asset |
| II | Permanent partial disability; temporary total disability > 3 months; major property damage |
| III | Minor injury; lost-workday injury; compensable injury; minor property damage |
| IV | Minimal threat; first aid; minor supportive treatment; still a standard violation |

### Step 2: Determine Accident Probability (Letter)

**Table E-9: Accident Probability Codes**

| Code | Description |
|---|---|
| A | Likely to occur immediately |
| B | Probably will occur in time |
| C | Possible to occur in time |
| D | Unlikely to occur |

### Step 3: Safety/Ergonomic RAC Matrix

**Table E-8:**

| Hazard Severity \ Accident Probability | A | B | C | D |
|---|---|---|---|---|
| I | 1 | 1 | 2 | 4 |
| II | 1 | 2 | 3 | 4 |
| III | 2 | 3 | 4 | 5 |
| IV | 4 | 4 | 5 | 5 |

---

## Method 3 — Noise RAC

### Step 1: Calculate HHSC for Noise

**Exposure Points for Steady-State Noise:**
- Convert 8-hour TWA to percent dose: D = 100 × 10^((TWA-85)/10)
- EP = D / 100
- Maximum 8 EP

**Exposure Points for Impulse Noise:**
- EP = (N/100) × 10^((Lpk-138)/5)
- Where N = number of impulse events per day; Lpk = peak noise level in dB

*Use the greater of steady-state or impulse exposure points if both are present. Do NOT add them.*

**Medical Effects Points for Noise:** Always assign 6 points (permanent hearing loss is the medical effect).

**Table E-10: Noise HHSC (EP + Medical Effects Points)**

| Total Points (EP + 6) | HHSC |
|---|---|
| 7–14 | II |
| < 7 | III |

### Step 2: Determine Mishap Probability Category

**Table E-11: Consistency of Exposure Points**

| Long-term consistency | 1 day/week | 2–4 days/week | 5 days/week |
|---|---|---|---|
| Not every week | 2 | 5 | 8 |
| Every week | 3 | 6 | 8 |

**Table E-12: Employee Number Points**

| # Exposed | Points |
|---|---|
| < 5 | 2 |
| 5–9 | 3–4 |
| 10–49 | 5–6 |
| > 49 | 7–8 |

**Table E-13: Mishap Probability Category**

| Total Points (Consistency + Personnel) | Mishap Probability Code |
|---|---|
| 14–16 | A |
| 10–13 | B |
| 5–9 | C |
| < 5 | D |

### Step 3: Noise RAC Matrix

**Table E-14:**

| HHSC \ Mishap Probability | A | B | C | D |
|---|---|---|---|---|
| I | 1 | 1 | 2 | 3 |
| II | 1 | 2 | 3 | 4 |
| III | 2 | 3 | 4 | 5 |
| IV | 3 | 4 | 5 | 5 |

*Note: RAC for noise is calculated without credit for hearing protection (HPDs). HPDs are last resort;
engineering controls must be evaluated first per DA Pam 40-503, App E-4b.*

---

## Shop Priority Code Reference (DA Pam 40-503, App D)

| Priority | Survey Frequency | General Criteria |
|---|---|---|
| 1 | Annual or more frequent | Never evaluated; RAC 1–2 deficiencies present; regulatory annual requirements (lead, asbestos, etc.); unstable process; SEG exposure > AL |
| 2 | Every 2 years | Hazards well-defined and controlled; stable processes; RAC 3 deficiencies; annual audiogram required |
| 3 | Every 3 years | Stable process; full regulatory compliance; RAC 4–5 only; no injury/illness recorded; primarily office/admin |

*Initial default for any unevaluated shop: Priority 1.*
*After survey, reassign based on findings.*

---

## Common Priority 1 Shop Examples (DA Pam 40-503, App D)

Aircraft/flightline, vehicle maintenance, welding/brazing/cutting, chemical cleaning/degreasing, 
painting/coating, laboratory operations, medical facilities, weapons and ordnance, asbestos work,
environmental response, fuels, pest control, protective services (fire), woodworking.
