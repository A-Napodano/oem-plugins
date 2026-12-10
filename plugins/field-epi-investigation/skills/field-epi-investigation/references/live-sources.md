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

How to read the NNDSS output: counts are provisional and by week reported to CDC, not onset date; "previous 52 week max" is a rough ceiling for "usual", not a baseline model; a "-" with flag "-" means no cases reported, "U" unavailable, "N" not reportable. State and installation numbers differ from the national tables, so for a local outbreak ask the user for the jurisdiction's own counts. If the script reports a network or dataset error, say that no live data was retrieved and give no remembered numbers in its place.

## When each is useful (10-step framework)

- **Step 1 to 3 (is there an outbreak?):** the jurisdiction's own surveillance counts for earlier years, to judge "more than expected". National weekly tables give a rough baseline only.
- **Step 4 (case definition):** the CDC definitions in this skill are on file; check the CDC page for a newer edition if the user needs the current one.
- **Step 8 to 10 (control and reporting):** alerts and current guidance from the health authority that owns the response.

## Sources

| Need | Source | Address |
|---|---|---|
| Notifiable disease counts by week and year (national) | CDC NNDSS weekly tables, via WONDER | wonder.cdc.gov/nndss |
| Health alerts to clinicians and health departments | CDC Health Alert Network (HAN) | cdc.gov/han |
| Weekly and published outbreak reports | CDC MMWR | cdc.gov/mmwr |
| Respiratory illness activity | CDC respiratory illness data and FluView | cdc.gov/fluview |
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
