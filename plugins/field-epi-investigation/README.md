# field-epi-investigation

Walks an outbreak investigation through the 10-step sequence from the CDC Field Epidemiology Manual. It tracks where you are rather than forcing the order, and it includes scripts so the arithmetic isn't done by hand.

**For:** residents and public health staff working a cluster, outbreak or "is this more than expected?" question.

## Try these prompts
- "We have 14 GI cases after a unit dinner. Help me start an investigation."
- "Here is my line list (CSV). Clean it, classify cases, and draw an epi curve."
- "Is 9 cases of legionellosis this month more than expected given the last 5 years?"
- "Who do I have to notify for a confirmed measles case in Maryland, and how fast?"
- "Three soldiers have Salmonella Enteritidis after a dining facility meal. Is Enteritidis up nationally or in Maryland, and what foods usually cause these outbreaks?"
- "Draft a preliminary report for leadership."

## What's inside
- Step-by-step guidance, output templates, and a case-control and cohort study aid.
- Python scripts for attack rates, odds ratios, Poisson outbreak detection, line-list cleaning, contact tracing dates and GIS spot maps.
- Live CDC data: NNDSS weekly counts, FluView and other respiratory signals, and for foodborne, waterborne and fungal outbreaks the BEAM Dashboard (Salmonella, STEC, Campylobacter, Shigella and Vibrio isolates and serotypes against the two-year average) and NORS outbreak history (past vehicles, water exposures and settings).
- References: CDC case definitions (the index dates each edition), Armed Forces Reportable Medical Events definitions, the Communicable Disease Toolkit sheets, and civilian and military reportable-condition lists.

## Requirements
- Core scripts use only the Python standard library.
- GIS mapping (`geo_analysis.py`) needs `pandas numpy geopandas folium geopy libpysal esda shapely requests`. See `references/gis-guide.md`.
- Live surveillance fetch needs internet.

## Limits
- Case definitions and reportable-condition lists change. Confirm against current CDC, state and DHA sources.
- Real case data are patient data. Use de-identified IDs, do not paste real line lists into anything you shouldn't, and check your agency's rules before geocoding or uploading.
- A drafting and analysis aid, not official guidance.

## Feedback wanted
- Did the steps match how you run an investigation? What's missing or in the wrong order?
- Any wrong or out-of-date case definition, reporting timeline or parameter?
- Did the scripts run on your data? Paste the error in an Issue.
- Which diseases or study designs should be added?
