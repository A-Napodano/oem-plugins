# Step 7 aids: generating and testing hypotheses

Use after the descriptive work in Step 5 (time, place, person). Pair with `scripts/study_design.py` (questionnaire, sample size, matching) and `scripts/epi_analysis.py` (attack rates, odds ratios).

## 1. Let the epidemic curve and the incubation period narrow the exposure

- The incubation range for many diseases is on file in `disease-parameters.csv` (`incubation_min_days`, `incubation_max_days`); each disease's toolkit sheet in `communicable-disease-toolkit/` and case definition in `case-definitions/` may add detail. Do not guess a range from memory.
- Exposure window for a case = onset minus the maximum incubation to onset minus the minimum. The first cases' windows tell where to look; windows shared by most cases point to a common exposure.
- Curve shape is a clue, not proof: a sharp single peak over about one incubation period suggests a common point-source exposure; a series of peaks about one incubation period apart suggests person-to-person spread; a long plateau suggests a continuing source. Check the curve with `epi_analysis.py --mode epicurve --svg`.
- Compare the shortest and longest intervals from exposure to onset (`--mode incubation`) with the disease's range: cases outside it may have a different exposure or different diagnosis.

## 2. Hypothesis table (one row per idea; update as evidence arrives)

| # | Hypothesis (exposure -> disease, in whom, where, when) | What would be true if it were right | What would show it wrong | How to test (questionnaire item, sample, study) | Status |
|---|---|---|---|---|---|

Keep refuted ideas in the table with the reason; record them in the state file too (`investigation_state.py hypothesis`).

## 3. Questions to ask, by pathway

Use the modules in `scripts/study_design.py --mode questionnaire` (food, water, contact, event, travel, animal, healthcare). Prompts beyond the questionnaire:

- **Common-source food or drink:** before interviews, list what has carried this agent before: `fetch_surveillance.py --mode nors --etiology <agent> [--serotype <serotype>] --primary-mode food` (past outbreak vehicles and settings) and, for Salmonella and other BEAM serotypes, `--mode beam --view concern --serotype <serotype>` (foods by burden and trajectory). Put them in the hypothesis table as leads. Then: what did the cases share that fewer controls shared? Ask for the full food history across the whole window, not only the most suspect meal; ask about shared sources (vendor, kitchen, delivery, water, ice).
- **Person-to-person:** who were the first cases' close contacts, and are later cases among them? Are cases clustered by room, unit, shift, or household? (Use `contact_tracing.py --mode sites` and the spatial tools.)
- **Environmental or water:** `fetch_surveillance.py --mode nors --etiology <agent> --primary-mode water` shows the water exposures and types (pools, splash pads, private wells, cooling towers) behind past outbreaks. A shared place, system, or event; changes just before the first cases (construction, plumbing, a boil-water notice, a new product).
- **Healthcare-associated:** a shared procedure, device, ward, or staff member.
- **Animal or vector:** exposure sites, season, bites, and animal illness nearby.

## 4. Choosing the analysis

- Defined, listable group (a banquet, a unit): cohort study and attack rates (`epi_analysis.py --mode attack_rate`).
- Large or undefined population: case-control study (`--mode case_control`); plan size and power first (`study_design.py --mode samplesize` / `power`); select controls from the same population that gave rise to the cases; match only if there is a reason, and then analyze as matched (`study_design.py --mode match`).
- Hypotheses must be formed before testing; many exposures tested at once will produce some chance associations. Report how many were examined.
- A statistically significant association is not yet a cause: consider confounding, bias in who was interviewed, and whether the biology fits (`steps-6-10.md`, Step 8, has the interpretation guide).
- If the cases are too few for the study to answer the question (the power calculation will show it), say so, and rely on descriptive evidence and laboratory links.
