# Live sources for current surveillance data and alerts

This skill's files are snapshots (the case definitions, reportable lists and disease parameters carry their own dates). They cannot tell you what is happening this week. Use this list when the user asks whether case counts are above baseline, what else is circulating, whether a health alert covers this condition, or whether a definition or reporting rule has changed.

How to use it: if a web tool is available, open the page and read it, and say which page and date you used. If not, tell the user what to look for and ask them to paste what they find. Never fill a current count or an alert from memory. The addresses below are top-level pages given from general knowledge and were not opened when this file was written, so confirm each loads before relying on it; if one has moved, search the organization's site for the title.

## Fetch script

`scripts/fetch_surveillance.py` pulls public aggregate numbers from open APIs; it needs internet and uses only the Python standard library. It sends only the public query terms (a condition name, a reporting area), never case or contact data. Run it from the skill folder:

- `--mode nndss --condition Pertussis --area Maryland --weeks 8`: weekly counts from CDC's "NNDSS Weekly Data" (data.cdc.gov), showing this week, the previous-52-week maximum and year-to-date against the prior year, with the dataset's last-update date. Reporting areas are states, regions ("NEW ENGLAND") or "US RESIDENTS". It was tested on pertussis, measles, tularemia and the national total.
- `--mode datasets --query "wastewater"`: finds other CDC open datasets by name, with their last-update dates. Use it to look for a dataset the script has no mode for, then read that dataset's own notes.
- `--mode updated --dataset x9gk-5huc`: when a dataset was last refreshed.
- `--mode fluview --region nat` (or `--region md`): influenza-like illness by week from CDC FluView ILINet, through Carnegie Mellon's Delphi Epidata V5 API. National and regional values are the population-weighted wILI; states are the unweighted ILI percentage. Tested for the nation and Maryland. (The older Delphi FluView endpoint was retired; this uses its replacement.)
- `--mode delphi --source nssp --signal pct_ed_visits_influenza --geo-type state --geo-value md`: any weekly signal in that API. Sources include `nssp` (share of emergency department visits for COVID-19, influenza, RSV or acute respiratory illness; tested for flu in Maryland), `fluview_ilinet`, `nwss` (wastewater, including influenza, RSV, measles and mpox; sewershed level, not tested), and `nhsn` (hospital admissions, not tested). Signal names are on https://cmu-delphi.github.io/delphi-epidata/api/v5_signals.html; a header-only empty answer means the signal or geography name is wrong. Anonymous use is limited to 60 requests an hour. Percent signals are shares of visits, not counts.

- `--mode beam --view trend|state|serotypes|concern --pathogen Salmonella`: CDC's BEAM Dashboard (Bacteria, Enterics, Ameba, and Mycotics), the lab-isolate data from PulseNet and partner systems behind https://www.cdc.gov/beam/dashboard/index.html. See "BEAM and NORS" below before using it.
- `--mode nors --etiology Salmonella --primary-mode food`: CDC National Outbreak Reporting System public data, the past outbreaks health departments reported. See "BEAM and NORS" below.

How to read the NNDSS output: counts are provisional and by week reported to CDC, not onset date; "previous 52 week max" is a rough ceiling for "usual", not a baseline model; a "-" with flag "-" means no cases reported, "U" unavailable, "N" not reportable. State and installation numbers differ from the national tables, so for a local outbreak ask the user for the jurisdiction's own counts. If the script reports a network or dataset error, say that no live data was retrieved and give no remembered numbers in its place.

## BEAM and NORS: foodborne, waterborne and fungal outbreaks

When the suspected agent is enteric, foodborne, waterborne or fungal, pull these alongside NNDSS. The data sit on data.cdc.gov (the "Download the data" links on the BEAM dashboard page), checked December 2026:

| Dataset (id) | What it holds | Refreshed | Script |
|---|---|---|---|
| BEAM Isolates by HHS Region (khic-yj26) | Monthly isolates per pathogen and HHS region, with the same months' average over the past two years | Monthly | `--mode beam --view trend [--area "Region 3"]` |
| BEAM Report Data (jbhn-e8xn) | Monthly isolates by state, source (human, food, animal, environment), specimen site, pathogen and serotype; outbreak-associated isolates; new outbreaks | Monthly | `--mode beam --view state --area Maryland [--serotype Enteritidis] [--source-type Food]` |
| BEAM Top 30 Serotypes (ch83-ush6) | Most common serotypes or species each month, with % change against the 2-year average | Monthly | `--mode beam --view serotypes` |
| BEAM Serotypes of concern: burden and trajectory (8na9-qgz7) | Salmonella and other serotypes ranked by illness burden and direction, by IFSAC food category | Occasionally (last January 2025) | `--mode beam --view concern [--food Chicken] [--serotype Newport]` |
| BEAM Serotypes of concern: illnesses and outbreaks (fvm6-ic5r) | Running totals of illnesses and outbreaks per serotype and food | Occasionally | not wrapped; open the dataset page |
| NORS public data (5xkq-dg7x) | Every reported foodborne, waterborne, person-to-person, animal-contact and environmental enteric outbreak since 1971: etiology, serotype or genotype, setting, food vehicle, water exposure, illnesses, hospitalizations, deaths | About yearly; public file through 2023 when checked | `--mode nors` |

What BEAM covers: **Salmonella, STEC, Campylobacter, Shigella and Vibrio only.** It has no public fungal, viral or parasitic series despite the "Mycotics" in the name. For those, use:

- Fungal: `--mode nndss --condition "Candida auris"` (clinical and screening) or `--condition Coccidioidomycosis`. Histoplasmosis and blastomycosis are not in the NNDSS weekly tables; ask the state health department, and see CDC's fungal disease pages (cdc.gov/fungal).
- Parasitic and other enteric or waterborne: `--mode nndss` for cryptosporidiosis, cyclosporiasis, giardiasis, legionellosis, listeriosis, vibriosis and hepatitis A; `--mode nors --etiology Norovirus` (or Cryptosporidium, Legionella, Giardia, Cyclospora) for past outbreak patterns.

How to read BEAM:

- Counts are isolates reported to the lab system, by month reported. Lab-confirmed isolates are a small fraction of illnesses, and culture-independent testing changes how many isolates exist.
- **The newest month is always incomplete** (in December 2026, November's Salmonella count was 76% of its usual level only because reports were still arriving). The script labels it; never call it a drop. The month before it can still rise.
- "Past 2-yr avg" is the same calendar month averaged over the two previous years. A ratio well above 1 for complete months is a signal to look at, not a determination (that is still Step 3 with the user's own data).
- State figures are where the isolate was reported, not the user's jurisdiction case counts, and an installation's cases are folded into the state's.
- "New outbreaks" is summed across rows and can count one outbreak more than once; read it as "outbreaks were recognized", and confirm any multistate cluster through the state epidemiologist (PulseNet cluster codes are not public).

How to read NORS:

- Finished outbreaks only, and the public file is a year or more behind. It can never confirm or rule out a current outbreak.
- Its use is Step 7: for this agent (and serotype or genotype), which foods, water exposures and settings caused outbreaks before. Those become hypotheses to test, not conclusions.
- Multistate outbreaks are filed under state "Multistate", so a state filter leaves them out; run it once with and once without `--area`.
- Small counts for a state and setting can point to a specific place; aggregate before sharing outside the response team.

## When each is useful (10-step framework)

- **Step 1 to 3 (is there an outbreak?):** the jurisdiction's own surveillance counts for earlier years, to judge "more than expected". National weekly tables give a rough baseline only.
- **Step 2 to 3, enteric or foodborne agent:** `--mode beam --view trend` and `--view state` to see whether the pathogen (and serotype) is running above its usual level nationally, regionally or in the state; `--view serotypes` to see whether the case serotype is common or rare this month.
- **Step 7 (hypotheses):** `--mode nors` and `--mode beam --view concern` for the vehicles, settings and water exposures historically linked to this agent and serotype.
- **Step 4 (case definition):** the CDC definitions in this skill are on file; check the CDC page for a newer edition if the user needs the current one.
- **Step 8 to 10 (control and reporting):** alerts and current guidance from the health authority that owns the response.

## Sources

| Need | Source | Address |
|---|---|---|
| Notifiable disease counts by week and year (national) | CDC NNDSS weekly tables, via WONDER | wonder.cdc.gov/nndss |
| Health alerts to clinicians and health departments | CDC Health Alert Network (HAN) | cdc.gov/han |
| Weekly and published outbreak reports | CDC MMWR | cdc.gov/mmwr |
| Respiratory illness activity | CDC respiratory illness data and FluView | cdc.gov/fluview |
| Enteric bacterial isolates, serotypes, and foodborne/waterborne outbreak history | CDC BEAM Dashboard and NORS | cdc.gov/beam/dashboard; NORS data at data.cdc.gov/d/5xkq-dg7x |
| Community wastewater detections | CDC National Wastewater Surveillance System | cdc.gov/nwss |
| Current case definitions | CDC NNDSS case definitions | ndc.services.cdc.gov |
| International outbreaks | WHO Disease Outbreak News | who.int/emergencies/disease-outbreak-news |
| State and local counts, alerts and reporting rules | The jurisdiction's health department (Maryland: Maryland Department of Health) | health.maryland.gov |
| Military surveillance and reportable events | Defense Health Agency public health pages; the Medical Surveillance Monthly Report; DRSi for reporting | health.mil, drsi.health.mil |

## What to say when you cannot look

"I can't check current counts or alerts from here. For this condition, look at <the page above> and the health department's own dashboard, and tell me what the recent weekly counts are. I'll compare them with the cases you have."

## Notes

- National tables lag by weeks and are counted by report date, not onset date; do not compare them directly with an onset-date epidemic curve.
- A state or installation may have stricter or different rules than the national page: the jurisdiction's own page wins.

## News-style aggregators: leads only

Sites such as outbreaktracker.live and outbreaknow.org repackage reports from CDC, WHO and other agencies into maps and counts; globalincidenttracker.com refused automated access when checked. None documents how its figures are produced or offers a data interface. Use them only to spot that something is being reported somewhere, then confirm it at the original agency page before saying anything to the user as fact, and cite the agency, not the aggregator.
