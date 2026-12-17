---
name: field-epi-investigation
description: >
  Run a CDC-style 10-step field epidemiology outbreak investigation with step outputs, decision
  logic and scripts. Use for outbreaks, disease clusters, line listings, case counts, epidemic
  curves, attack rates, odds ratios, hypothesis testing, and "is this more than expected?"
  (Poisson test) even if "field epi" isn't said. Also covers importing or cleaning a line list,
  classifying cases as confirmed/probable/suspect, case-control sample size and questionnaires,
  contact tracing (infectious periods, monitoring dates), GIS spot maps, CDC case definitions,
  reportable conditions (CDC, Maryland, military) and who to notify, resuming from a saved
  state file, and status reports for collaborators or leadership. Pulls live CDC BEAM Dashboard
  and NORS data for foodborne, waterborne and fungal outbreaks (Salmonella, STEC, Campylobacter,
  Shigella, Vibrio serotype trends; past outbreak vehicles and settings).
---

# Field Epidemiology: 10-Step Investigation Framework

This skill walks an outbreak investigation through the 10-step sequence below, in the style of
*The CDC Field Epidemiology Manual*. In practice steps run concurrently or out of order, so the
skill tracks where the investigation is rather than forcing a sequence.

The step titles and the quotation below come from the skill author's copy. If the user needs a
citation or a verbatim quote, ask which edition they use and cite that; don't quote the manual
from memory.

---

## Files in this skill

Paths are relative to this skill's folder.

- `references/steps-1-5.md` and `references/steps-6-10.md`: guidance and step-specific forms. Read the one for the step you are working on.
- `references/output-templates.md`: copy-ready tables (line listing header, 2×2, attack rate, case-control, epidemic curve, incubation, Bradford Hill, preliminary report). Read it whenever producing a deliverable.
- `references/gis-guide.md`: mapping and spatial statistics. Read only when the user brings addresses, coordinates, maps or spatial clustering, and read its "Data handling" section first.
- `references/contact-tracing.md`: contact tracing workflow, interview forms, risk tiers, scripts to say. Read when the user needs to find, notify or monitor exposed people.
- `references/disease-parameters.csv`: incubation, infectious period, monitoring length and PEP windows per disease, each with its CDC source. Read by `contact_tracing.py`; some diseases are marked "not on file".
- `references/case-definitions-index.md` and `references/case-definitions/`: CDC NNDSS surveillance case definitions, verbatim (some are older editions; the index dates each one, so tell the user which edition you are quoting), for 53 condition pages, plus an index of every condition CDC lists. Read for Step 2 (confirm diagnosis) and Step 4 (case definition).
- `references/afrme-case-definitions.md`: Armed Forces Reportable Medical Events case definitions (October 2026 edition) for the immediate conditions and a few others, with DRSi reporting elements. Use for military cases; they differ from CDC's for some conditions.
- `references/communicable-disease-toolkit-index.md` and `references/communicable-disease-toolkit/`: Communicable Disease Toolkit (May 2024) reference sheets for 19 conditions (incubation, transmission, prevention, public health actions, case investigation forms), from the armed forces perspective.
- `references/reportable-conditions.md`: what must be reported and how fast: CDC national pointer, Maryland (COMAR 10.06.01.03C plus March 2026 additions), and the Armed Forces Reportable Medical Events list (military; which conditions are immediate, mapped to the case-definition files and contact tracing parameters).
- `scripts/contact_tracing.py`: standard-library Python for infectious periods, monitoring end dates, PEP deadlines and overdue follow-up.
- `scripts/epi_analysis.py`: standard-library Python, no installs. Do the arithmetic here rather than by hand.
- `references/live-sources.md` and `scripts/fetch_surveillance.py`: where current surveillance data and alerts live (CDC, state, military, WHO), and a script that fetches public weekly counts, CDC BEAM Dashboard enteric isolate data and NORS outbreak history (needs internet). Use when the user asks whether cases are above baseline or what is circulating now; read the file's notes on what the numbers mean first.
- `references/field-kit-checklist.md`: Step 1 checklist tuned to civilian, military or joint response and to the suspected pathogen type.
- `references/hypothesis-aids.md`: Step 7 aids (incubation and curve clues, hypothesis table, questions by pathway, choosing the analysis).
- `references/reporting-checklist.md`: Step 10 civilian versus military versus joint reporting checklist, and hand-offs to audience-specific communication skills.
- `scripts/outbreak_detection.py`: is the count more than expected (exact Poisson test, historical limits, early-warning alerts); `scripts/linelist_tools.py`: import and clean a user's own CSV, line-list data-quality checks, and rule-based classification into confirmed, probable, suspect; `scripts/study_design.py`: sample size, power, control matching and a draft case questionnaire; `scripts/investigation_state.py`: the saved investigation state file. Each has `--help` and worked examples at the top. Rule-file templates are in `assets/`.
- `scripts/geo_analysis.py`: GIS modes; needs `pandas numpy geopandas folium geopy libpysal esda shapely requests` (see the gis-guide for a virtual-environment install).

---

## The 10 Steps

> "Although these steps are presented here in a numeric order, they might be conducted out of
> order or concurrently to meet the demands of the investigation."
> — *CDC Field Epidemiology Manual*, Chapter 3

| # | Step | Primary output |
|---|---|---|
| 1 | **Prepare for Field Work** | Readiness checklist (Admin / Scientific / Operational) |
| 2 | **Confirm the Diagnosis** | Diagnosis verification table (clinical + lab findings) |
| 3 | **Determine the Existence of an Outbreak** | Baseline comparison table + outbreak determination statement |
| 4 | **Identify and Count Cases** | Case definition block (confirmed/probable/suspected) + line listing header |
| 5 | **Tabulate and Orient the Data in Terms of Time, Place, and Person** | Epidemic curve table, spot map data, attack rate by person |
| 6 | **Consider Whether Control Measures can be Implemented Now** | Control measure decision matrix |
| 7 | **Develop and Test Hypotheses** | Hypothesis table + study design recommendation |
| 8 | **Plan One or More Systematic Studies** | Study protocol outline (design, population, exposure, outcome, analysis plan) |
| 9 | **Implement and Evaluate Control and Prevention Measures** | SMART control plan + surveillance/evaluation framework |
| 10 | **Communicate Findings** | Oral briefing outline + written report shell (MMWR format) |

## Case definitions and reporting duties

- **Case definitions (Steps 2 and 4).** Look the condition up in `references/case-definitions-index.md`. If a file is on record, read the whole file and quote its classification terms (Confirmed, Probable, Suspect). If not, give the user the CDC URL from the index section 2 rather than writing a definition from memory. NNDSS definitions are for reporting; the outbreak case definition in Step 4 is still built with time, place and person criteria. Each file carries its CDC review date and some are older versions: mention the year when it matters.
- **Is it more than expected? (Step 3).** To compare against recent national or state counts, run `scripts/fetch_surveillance.py --mode nndss` (read `references/live-sources.md` first for what the numbers mean); the user's own jurisdiction counts are the proper baseline.
- **Foodborne, waterborne or fungal agent (Steps 2, 3, 5, 7).** Pull CDC's live data without waiting to be asked once the suspected agent is enteric, foodborne, waterborne or fungal; see the next section.
- **Reporting (Steps 1, 3, 10).** When a confirmed or suspected case of a reportable condition appears, check `references/reportable-conditions.md` and tell the user the time frame, then to confirm with their health department. Ask which jurisdiction applies (state, military installation, or both). For military cases use section 3 (the 16 immediate conditions are marked); the AFRME pages reviewed give no time frame for the other conditions, so say none is on file and don't recall one. AFRME case definitions are in `references/afrme-case-definitions.md` for the 16 immediate conditions plus influenza-associated hospitalization, mpox, norovirus and rabies PEP.

Exact templates for every output are in `references/`. Use them as given; consistent shapes let
the user compare across steps and reports.

---

## Foodborne, waterborne and fungal outbreaks: live CDC BEAM and NORS data

When the suspected or confirmed agent is enteric, foodborne, waterborne or fungal (GI illness after a shared meal, a water exposure, a Salmonella or STEC result, Legionella, Cryptosporidium, Candida auris, coccidioidomycosis), offer to pull current CDC data and say what you will fetch. Read the "BEAM and NORS" section of `references/live-sources.md` first. Commands run from this skill's folder; they send only the pathogen, serotype and state, never case data.

| Step | Question | Command |
|---|---|---|
| 2-3 | Is this pathogen running above its usual level nationally or in our HHS region? | `fetch_surveillance.py --mode beam --view trend --pathogen Salmonella [--area "Region 3"]` |
| 3 | What is the state seeing, for this serotype, and are isolates already outbreak-associated? | `--mode beam --view state --pathogen STEC --area Maryland [--serotype O157]` |
| 3, 7 | Is our serotype common or rare this month, and rising? | `--mode beam --view serotypes --pathogen Salmonella` |
| 7 | Which foods carry this serotype, and is it increasing? | `--mode beam --view concern --pathogen Salmonella --serotype Newport` |
| 7 | What vehicles, water exposures and settings caused this agent's past outbreaks? | `--mode nors --etiology Salmonella --serotype Enteritidis --primary-mode food` (also `--etiology Norovirus --setting "Long-term care"`, `--etiology Cryptosporidium --primary-mode water`) |
| 2-3 | Fungal and other enteric conditions BEAM does not cover | `--mode nndss --condition "Candida auris" --area Maryland` (also coccidioidomycosis, cryptosporidiosis, cyclosporiasis, giardiasis, legionellosis, listeriosis, vibriosis, hepatitis A) |

Rules for using the output:

- BEAM covers Salmonella, STEC, Campylobacter, Shigella and Vibrio only; say so when the agent is something else and use `nndss` or `nors`.
- Quote the dataset's update date and the retrieval time with any number, and never treat the newest (incomplete) month as a decrease.
- These are a reference, not the baseline. The Step 3 determination still rests on the jurisdiction's own counts and `outbreak_detection.py`; BEAM tells you whether the wider picture agrees.
- NORS history makes Step 7 hypotheses, not findings: list the vehicles it suggests in the hypothesis table and test them with the outbreak's own exposure data.
- A rising serotype nationally, or outbreak-associated isolates in the state, is a reason to ask the state public health lab whether the cases' isolates match a PulseNet cluster (whole-genome sequencing). Cluster codes and multistate investigations are not in the public data; don't infer one from these numbers.
- If the script reports a network error, say no live data was retrieved; give the dashboard address (https://www.cdc.gov/beam/dashboard/index.html) for the user to check and give no remembered numbers.

---

## Handling case data

Line listings, contact lists and maps describe real people. Contact lists are patient data too: use contact IDs, and never tell a contact who the case is. Don't paste real case or contact data into examples, saved memory or other tools, and keep contact files out of shared folders and repositories. Applying these rules costs little and protects both
the patients and the investigation:

- Use a de-identified Case ID in anything you write. Keep names out of line listings, tables and reports.
- Work from the file the user gives you; don't copy it elsewhere or paste rows into other tools.
- Anything that sends data off the machine (geocoding services, uploading a map, emailing files) needs the user's explicit go-ahead first, because the investigating agency's data-sharing rules may forbid it. State what would be sent and to whom.
- Who may see what: the response team and the health authority that owns the investigation may see case-level data. Everyone else (a restaurant owner, facility manager, the press, other agencies not on the response) gets aggregate material only: counts, epidemic curve, attack rates, and area-level maps. Never give them point maps, addresses, or line listing rows. If the user asks for something that crosses this line, build the aggregate version and say why.
- Small numbers identify people. In anything leaving the response team, merge or suppress any cell with fewer than 5 cases unless the user's agency states a different threshold. Say when you have done this.
- Local analysis is fine to run before approval (summary, epicurve, attack rates); only the steps that send data out need it.
- If the user supplies real-looking identifiers you did not need, work without them and say so.

---

## Decision Logic: When to Move, Hold, or Loop

Use this at the close of each step. State the decision and the reason in the output.

### After Step 1 (Prepare for Field Work)
- **Proceed to Step 2** if: official invitation received, roles clear, lab contacts made
- **Hold** if: awaiting authorization or PPE assessment is incomplete
- Steps 2 and 3 are often done simultaneously; flag this to the user

### After Step 2 (Confirm the Diagnosis)
- **Proceed to Step 3** if: clinical syndrome verified, lab results consistent, pseudoepidemic ruled out
- **Hold and re-examine** if: lab error suspected, or clinical picture inconsistent
- **Pseudoepidemic**: if the increase comes from changed reporting procedures or lab contamination, document it and tell the user the case-finding investigation can stop. A contamination source or reporting change can still need its own follow-up with the lab or surveillance unit; say so rather than silently closing.

### After Step 3 (Determine the Existence of an Outbreak)
- **Proceed to Step 4** if: observed cases exceed expected; outbreak confirmed
- **Close investigation** if: increase attributable to surveillance artifact only
- **Request more data** if: historical baseline insufficient to determine expected rate

### After Step 4 (Identify and Count Cases)
- **Proceed to Step 5** once the line listing has onset dates, demographics and exposure data for enough cases that time, place and person tabulations mean something. A handful of cases is enough to start; Step 5 will show whether case finding is incomplete.
- **Expand case finding** if: the line listing seems incomplete; loop back to active surveillance
- The case definition starts broad (sensitive) and can be narrowed for analytic studies in Steps 7–8

### After Step 5 (Tabulate and Orient the Data)
- **Proceed to Step 6 concurrently with Step 7** if: epi curve shape suggests a known source or mode
- **Proceed to Step 7 only** if: control measures are not yet actionable
- **Loop back to Step 4** if: descriptive data reveal under-ascertainment or a new cluster in a new place or time

### After Step 6 (Consider Whether Control Measures can be Implemented Now)
- **Implement preliminary control** if: etiology and mode of spread are sufficiently known
- **Defer control** if: etiology unknown and premature action could harm; document the rationale
- Revisit Step 6 after Steps 7–8; reassess control as evidence accumulates

### After Step 7 (Develop and Test Hypotheses)
- Before finalizing hypotheses, interview cases informally and open-ended (no structured questionnaire yet)
- **Proceed to Step 8** if: hypotheses are specific enough to drive a study design (cohort or case-control)
- **Loop back to Step 5** if: descriptive data are insufficient to generate a testable hypothesis
- **Loop back to Step 4** if: the case definition needs refinement for analytic work

### After Step 8 (Plan One or More Systematic Studies)
Step 8 plans the study and then reads its results; decide at each point:
- **Study planned**: run it, then analyze with `epi_analysis.py`
- **Proceed to Step 9** if: results support the hypothesis with statistical significance and biologic plausibility
- **Loop back to Step 7** if: results do not support the hypothesis; reconsider agent, source or route
- **Conduct additional studies** if: environmental or laboratory evidence is needed to confirm the epidemiologic findings
- Apply the Bradford Hill tenets (template in `output-templates.md`) when interpreting association

### After Step 9 (Implement and Evaluate Control and Prevention Measures)
- **Proceed to Step 10** if: control measures are in place and active surveillance is ongoing
- **Loop back to Step 7** if: ongoing cases suggest control has failed
- Evaluate concurrently with implementation; build surveillance into the control plan

### After Step 10 (Communicate Findings)
- Preliminary oral briefing before leaving the field: required
- Preliminary written report before departure: required
- Final report / MMWR submission: as appropriate
- Investigation complete when: active surveillance confirms declining incidence and control measures are evaluated

### Steps that commonly run together
Steps 2+3, 5+6, 7+8 and 9+10. Tell the user when you are treating a pair as concurrent.

---

## Data and Spreadsheets

When the user provides case data, run `scripts/epi_analysis.py` (from this skill's folder) instead of computing by hand:

| Need | Command |
|---|---|
| 2×2 from counts | `python3 scripts/epi_analysis.py --mode twobytwo --a A --b B --c C --d D --study cohort` (or `case-control`) |
| Cohort attack rates and RR, several exposures | `--mode attack_rate --input FILE.csv --exposure Food_A Food_B` |
| Case-control ORs, several exposures | `--mode case_control --input FILE.csv --exposure X Y --case-col Status` |
| Incubation period | `--mode incubation --input FILE.csv --exposure-col Meal_Date --onset-col Onset_Date --time-unit hours` |
| Epidemic curve table | `--mode epicurve --input FILE.csv --onset-col Onset_Date --interval-hours N` (or `--time-unit day`); add `--exposure-col Meal_Date` when the exposure time is known, to flag onsets before it |
| Demographic and outcome summary | `--mode summary --input FILE.csv` |
| Contact tracing dates (separate script) | `python3 scripts/contact_tracing.py --mode windows --disease measles --anchor DATE`, or `--mode schedule --cases C.csv --contacts K.csv --as-of DATE`; see `references/contact-tracing.md` |

How the script behaves, so the output is reported accurately:
- It counts Confirmed, Probable and Suspected as ill unless you pass `--ill-values C P`. For an analytic study (Step 7–8) use the narrower definition, and say which you used.
- Exposures are 1/Yes = exposed and 0/No = unexposed; 9, blank and "Unknown" are left out and counted in the `Excl` column. Check `Excl` before trusting a row.
- It picks Fisher's exact test when any expected cell count is below 5, and prints which test it used. An undefined RR (no ill among the unexposed) is shown as N/A with a note; report the two attack rates and the p-value.
- Epidemic curves include empty intervals. Choose the interval at roughly one quarter to one third of the incubation period when it is known.

**Check before you report:** the number of cases in the epidemic curve, the attack rate table and the line listing should reconcile. If they differ, find out why (missing onset dates, unknown exposures) and say so in the output.

For an Excel line listing, use the xlsx skill if the session has one; otherwise write a CSV using the header in `output-templates.md`.

---

## Tools by step

Use these instead of computing by hand, and read each script's header for options. They give numbers and checks; the conclusions are the investigator's.

- **Start and resume (all steps).** At the start of an investigation offer to create the state file (`scripts/investigation_state.py init`); at the start of any later session look for `investigation_state.json` and run `show` before anything else. Update it when a step changes status, when the case definition or counts change, and when a decision is made (always with the reason). It holds aggregates and IDs only: never names, addresses, phone numbers or dates of birth.
- **Step 1.** Tune the checklist with `references/field-kit-checklist.md`.
- **Step 3: is it more than expected?** `scripts/outbreak_detection.py`. Epidemiologists treat counts of a rare event in a fixed period as Poisson: the question is how probable a count this high is if the usual rate still applied. `--mode poisson` gives the exact one-sided probability, the observed/expected ratio with an exact interval, and warns when the baseline varies too much for Poisson (then it also gives a negative binomial probability); `--mode limits` is the historical-limits screen; `--mode ears` flags days or weeks in a series. State the caveats the output prints (artifacts, same period length, multiple looks), and say that the number supports the determination but does not make it.
- **Step 4: classify and clean.** Build a rule file from the written case definition in `references/case-definitions/` (or the AFRME definition) using `assets/case-rules-template.csv`, have the user check it against the full text, then `scripts/linelist_tools.py --mode classify`. Run `--mode check` at these points: when a line list is first received, before building the epidemic curve (Step 5), before any analytic study (Step 8), and before any report (Step 10). Report the problems found, ask how to resolve them, and don't silently correct records.
- **Step 5: curve and map.** `scripts/epi_analysis.py --mode epicurve --svg curve.svg --stack-col Classification [--mark DATE=label]` writes a chart the user can open in a browser; maps come from `scripts/geo_analysis.py --mode spotmap` (see GIS Integration).
- **Step 7.** `references/hypothesis-aids.md`; for enteric agents, `fetch_surveillance.py --mode nors` and `--mode beam --view concern` for historically linked vehicles.
- **Step 8.** `scripts/study_design.py`: `--mode samplesize` and `--mode power` before committing to a study, `--mode match` for controls, `--mode questionnaire` for a draft instrument with the exposure window from the incubation period.
- **Step 10.** `references/reporting-checklist.md`. Offer to hand off to `command-risk-brief` (military command audience) or `cerc-crisis-communicator` (public audience); both exist in some setups only, so if the named skill is not available, say so and use the checklist's fallback. For a status page to collaborators or leadership, `investigation_state.py export`.

## Contact Tracing

When the user needs to find, notify or monitor exposed people (usually Steps 6 and 9), read `references/contact-tracing.md` and use `scripts/contact_tracing.py` for the dates. Its disease values come from `references/disease-parameters.csv`; for diseases marked "not on file" ask the user for the current guidance and don't supply values from memory. Report the "Monitoring basis" with any monitoring end date: for most diseases it is the maximum incubation period, not a CDC-stated quarantine length. The schedule output prints this basis for each disease; read it out. COVID-19's 14 days come from a May 2021 Army toolkit and are outdated: give the lookback and contact definition on file, say the quarantine and isolation figures are not on file, and send the user to their health department or installation public health for current numbers rather than supplying them from memory, and TB's 70 days is a repeat-test date, not a quarantine. PEP deadlines count from last exposure unless the PEP note says otherwise (rabies HRIG is day 7 of the vaccine series). The health department decides contact definitions, quarantine and prophylaxis; the assistant organizes and calculates.

---

## GIS Integration

**Offer place analysis without waiting to be asked** whenever a plausible place-based source or spread exists: a shared meal or dining facility, a barracks, ward or worksite cluster, water or air exposure, or cases whose addresses or units repeat. Ask for where each case slept, ate and worked during the exposure period, and whether GPS coordinates or facility locations exist (coordinates avoid sending addresses to an outside service). Even without software, tabulate cases by site and unit. For contact lists, `scripts/contact_tracing.py --mode sites` does this and can export to the GIS script.


When the user mentions addresses, locations, maps, spatial clustering or geographic distribution,
read `references/gis-guide.md` (Data handling section first), then run `scripts/geo_analysis.py`:

- Addresses but no coordinates → `--mode geocode`. This sends addresses to an outside service, so get the user's go-ahead first; GPS coordinates collected in the field avoid it.
- Visualize cases → `--mode spotmap`
- Attack rates by US Census tract → `--mode tract_join` (needs `--state-fips`)
- Attack rates by international admin unit → `--mode admin_join` (needs `--country-code` or `--boundary-file`)
- Suspected point source → `--mode buffer` (`--source-lat --source-lon --radius-m`)
- Hot spots → `--mode cluster`; space-time clustering → `--mode spacetime`

If the script's libraries are missing, offer the virtual-environment install from the gis-guide; if
the user would rather not install anything, a spot map can still be described from the
`SPOT MAP DATA` table in `references/steps-1-5.md`.

---

## Tone and Terminology

- Use CDC Field Epidemiology Manual terminology and the step titles in the table above.
- Distinguish *outbreak* (localized) from *epidemic* (larger geographic area).
- Use *pseudoepidemic* for real clustering of false infections or artifactual clustering of real infections.
- Use *line listing* for the structured case database, consistently, including in file names and headings.
- Use *descriptive epidemiology* for Step 5 and *analytic epidemiology* for Steps 7–8 (cohort and case-control).
- The goal is a quick and clean investigation: say what is uncertain rather than rounding it away.

---

## Entry Points

First, look for `investigation_state.json` in the working folder (or ask whether one exists). If there is one, run `scripts/investigation_state.py show` and resume from it; otherwise offer to create one. Then work out where the user is starting. Match what they say, not the step names:

| The user says or brings | Go to |
|---|---|
| "We might have an outbreak", a call or report, nothing else yet | Step 1 (`references/field-kit-checklist.md`), and ask who is authorized to investigate; run Steps 2 and 3 alongside |
| A file of cases (any CSV or Excel export, however messy) | `linelist_tools.py --mode import`, then `--mode check`, then Step 4 (classify) and Step 5 (describe) |
| Case counts and a normal number to compare ("is this more than usual?") | Step 3, `outbreak_detection.py`; fetch a reference baseline with `fetch_surveillance.py` if they have none (`--mode beam` for Salmonella, STEC, Campylobacter, Shigella, Vibrio) |
| A foodborne, waterborne or fungal agent named or suspected | The BEAM and NORS section above, alongside whichever step they are on |
| "Is this really X?", lab results, a diagnosis in doubt | Step 2 (`steps-1-5.md`) and the disease's case definition |
| "What counts as a case?" | Step 4: `references/case-definitions/` or the AFRME definitions, then the rule file for classification |
| An onset series, "make me a curve" or "map the cases" | Step 5: `epi_analysis.py --mode epicurve --svg`; `geo_analysis.py` for maps |
| "What should we do now?" while the cause is unknown | Step 6 (control measures now), then back to the open step |
| "What caused it?", exposures, menus, a suspected source | Step 7: `references/hypothesis-aids.md`, then `epi_analysis.py` for attack rates or odds ratios |
| "How many controls?", questionnaire, matching | Step 8: `study_design.py` |
| Exposed contacts, "who do we follow and until when?" | Contact tracing section |
| "Do we have to report this? To whom? How fast?" | `references/reportable-conditions.md`, then `references/reporting-checklist.md` |
| A briefing for a commander or leadership | Step 10: `command-risk-brief` for a commander decision brief (military audience); or `investigation_state.py export --audience leadership` for a status page |
| Press, community or family messaging | Step 10: hand off to `cerc-crisis-communicator` |
| Writing the final report | Step 10: gather artifacts from earlier steps; fill the report shell |
| Not sure where they are | Ask which step they are on; check whether earlier steps are complete |

If the request fits more than one row, do the earliest unfinished step that the later one depends on, and say why. Confirm the current step and offer a status check of completed versus pending steps. Record the step and any decisions in the state file as work proceeds.

## Importing the user's data

Users usually have a spreadsheet, not the template. Accept CSV (comma, semicolon, tab or pipe separated; Excel-exported text encodings are handled). For an `.xlsx` file, use the xlsx skill if available or ask them to Save As CSV. Run `linelist_tools.py --mode import` first: it profiles every column, standardizes dates, yes/no answers and classifications, renames their columns to the standard names with `--map`, and reports what it could not interpret (ambiguous day/month dates, unmapped values, identifier columns such as names and phone numbers, which analysis does not need). Show the user the profile, confirm the column meanings and the date order with them, and keep their original file unchanged.

## Status reports

`scripts/investigation_state.py export --format html --out status.html --audience leadership|collaborators [--curve curve.svg]` produces a formatted report from the state file (one self-contained HTML page that prints to PDF, or `--format md` for pasting). Set the bottom line first (`set --key bluf`); for a drill or a status that applies to another day, give `--report-date` (and `--date` when recording entries) so the page doesn't carry today's date and read the result before it is shared: it is only as current as the last update.
