# Live Data Sources for Humanitarian Response

Read this when populating Phase 1 (situational assessment) or any time the response requires live operational data. The skill design assumes live data is essential — assessments built on stale or generic data are operationally useless.

For each source: what it covers, how to access, what to extract, refresh cadence, known limitations.

## Quick triage — which source for which question

| Question | Primary source | Backup |
|---|---|---|
| Is there an active emergency in country X? | ReliefWeb | ACAPS |
| How many refugees, where, from where? | UNHCR Operational Data Portal | UNHCR Refugee Statistics |
| How many IDPs, where, intentions? | IOM DTM | OCHA HumanitarianResponse.info |
| Crisis profile and severity ranking | ACAPS | INFORM Index |
| Disease outbreak status | WHO Emergencies | Country MOH bulletin |
| Funding status of the response | OCHA FTS | UNHCR funding update |
| Cluster activation and lead agencies | HumanitarianResponse.info | Country-specific HRP |
| Sector-specific assessment data | Cluster website (e.g., globalprotectioncluster.org) | Joint assessment reports on ReliefWeb |
| US disaster baseline | FEMA OpenFEMA | State emergency management |
| US health and demographic baseline | Census ACS / CDC PLACES | County health rankings |

## ReliefWeb — https://reliefweb.int

**What it is.** OCHA's humanitarian information platform. Aggregates situation reports, flash updates, response plans, assessment reports, news, and analyses from across the humanitarian system. Probably the single most useful starting point for Phase 1.

**What to extract.**
- Latest **OCHA Flash Update / Situation Report** for the country and event
- **Humanitarian Needs Overview (HNO)** if available — annual, comprehensive, by country
- **Humanitarian Response Plan (HRP)** — strategy, sector targets, funding requirements
- Recent **assessment reports** from cluster joint assessments, REACH, ACAPS, etc.
- Affected population estimates with date stamps and sources

**Access.** Web search retrieves directly. Use the country page (e.g., reliefweb.int/country/eth) and the disaster type filter.

**Cadence.** Updates within hours of major events; SitReps typically issued every 1–7 days during acute emergencies.

**Limitations.** Aggregates reports from many actors with varying quality and timeliness. Numbers from different sources may not reconcile — note the source and date for any figure used.

## UNHCR Operational Data Portal — https://data.unhcr.org

**What it is.** UNHCR's authoritative data on refugees and other persons of concern. Country-specific operations pages give registered counts, demographic breakdowns, and locations.

**What to extract.**
- Total registered refugees and asylum-seekers in country
- Breakdown by country of origin
- Breakdown by location (camp/site/urban)
- Demographic breakdown (age, sex)
- Persons with specific needs (where reported)
- Trends over time

**Access.** Web-accessible. Operation pages are typically at data.unhcr.org/en/situations/[situation-name] or by country.

**Cadence.** Often updated weekly or monthly depending on operation.

**Limitations.** "Registered" counts may understate true population (people who haven't approached UNHCR yet) or overstate (slow deregistration of departures). For very recent emergencies, registration may lag the population on the ground by weeks.

## UNHCR Refugee Statistics — https://www.unhcr.org/refugee-statistics

**What it is.** Annual and quarterly statistical compilations. Useful for global figures, historical trends, and country-of-origin / country-of-asylum matrices.

**What to extract.** Time series, large-N statistics. Less operationally useful than ODP for active responses.

## IOM Displacement Tracking Matrix (DTM) — https://dtm.iom.int

**What it is.** IOM's global system for tracking and monitoring displacement and population movements. Provides site-level data on IDPs (and sometimes refugees and migrants).

**What to extract.**
- Site assessments — number of IDPs at each location, demographics
- Mobility tracking — flow data, where people are coming from / going to
- Multi-sectoral location assessments (where conducted) — basic services, infrastructure
- Intention surveys — return intentions, integration plans
- Event tracking — displacement triggers and responses

**Access.** Web-accessible. Country-specific dashboards. Most public datasets downloadable as CSV/Excel.

**Cadence.** Varies by operation. Some operations run rolling assessments updated monthly.

**Limitations.** Coverage is uneven globally — strongest in IOM operational countries, weaker elsewhere. Data quality depends on access to sites.

## ACAPS — https://www.acaps.org

**What it is.** Independent humanitarian analysis. Crisis briefs, severity assessments, scenario analyses, thematic reports.

**What to extract.**
- **Country crisis briefs** — concise context narrative, drivers, affected populations, response challenges
- **INFORM-derived severity rankings** — comparative severity across crises
- **Scenarios** — likely trajectories over 3–6 months, useful for Phase 1 forecast section
- Thematic analyses (e.g., on access, on specific population groups)

**Access.** Web-accessible.

**Cadence.** Regular publication; major crises get rapid response briefs.

**Limitations.** Analytical/secondary source — not primary data. Use to triangulate and contextualize, not as primary numbers.

## WHO IRIS / WHO Emergencies — https://www.who.int/emergencies

**What it is.** WHO's emergency operations data and publications. IRIS is the institutional repository.

**What to extract.**
- Disease outbreak news (DONs) for the country
- Emergency Event Reports
- WHO health cluster bulletins
- EWARS data where published
- Vaccination coverage data
- Joint External Evaluations (country health system capacity)

**Access.** Public web. Some operational dashboards (HeRAMS) require login.

**Limitations.** Health-specific. WHO data sometimes lags country MOH data — cross-reference where possible.

## OCHA Humanitarian Insight (HumanitarianResponse.info) — https://www.humanitarianresponse.info

**What it is.** OCHA's operational portal for cluster-coordinated responses. Country pages list active clusters, contact people, meeting schedules, and shared resources.

**What to extract.**
- Cluster activation status and lead agencies in country
- Cluster strategy documents and dashboards
- 4W matrices (Who does What Where When) — operational presence by partner
- Joint needs assessments
- Funding tracker

**Access.** Public-facing portal; some sub-pages and operational dashboards may require login.

## OCHA Financial Tracking Service (FTS) — https://fts.unocha.org

**What it is.** Funding tracker for humanitarian appeals.

**What to extract.**
- HRP / Flash Appeal funding requirements vs. funded
- Funding by donor, by sector, by recipient
- Carryover and pledges

**Used when** the response plan needs to address funding gaps or coordinate with appeals.

## INFORM Index — https://drmkc.jrc.ec.europa.eu/inform-index

**What it is.** EU JRC's global, open-source risk assessment tool. Country-level indices for humanitarian crisis risk.

**What to extract.**
- Risk components (hazard, vulnerability, lack of coping capacity)
- INFORM Severity Index for active crises
- Sub-national INFORM where available

**Used for** baseline context and comparative severity.

## Cluster-specific dashboards

Each global cluster maintains its own data and analysis. Bookmark the major ones:

- **Global Protection Cluster** — globalprotectioncluster.org
- **Global WASH Cluster** — washcluster.net
- **Global Shelter Cluster** — sheltercluster.org
- **Global Health Cluster** — healthcluster.who.int
- **Global Nutrition Cluster** — nutritioncluster.net
- **Global Food Security Cluster** — fscluster.org
- **Global Education Cluster** — educationcluster.net
- **Global CCCM Cluster** — cccmcluster.org
- **Logistics Cluster** — logcluster.org
- **Emergency Telecommunications Cluster** — etcluster.org
- **Early Recovery / UNDP** — recovery.undp.org

Country-level cluster pages (typically under HumanitarianResponse.info) carry the most operationally relevant content.

## CONUS / US sources

For US domestic disaster scenarios:

- **FEMA OpenFEMA** — open.fema.gov — disaster declarations, IA/PA data, registrant data
- **National Weather Service** — weather.gov — event summaries, advisories, forecasts
- **State emergency management agencies** — state-specific portals; e.g., Florida Division of Emergency Management, Texas Division of Emergency Management
- **CDC PLACES** — cdc.gov/places — county- and census-tract-level health and social-determinant baselines
- **Census ACS** — census.gov — demographic, economic, housing baselines for affected counties/tracts
- **County Health Rankings** — countyhealthrankings.org — composite county health indicators
- **Local health departments** — varies by jurisdiction; check state DOH directories
- **VOAD** — nvoad.org — directory of voluntary organizations active in disasters by state

Refugees in the US fall under USCIS / ORR (Office of Refugee Resettlement) frameworks for resettled refugees, plus UNHCR mandate where applicable. Domestic disaster response affecting refugee or asylum-seeker populations needs to consider both the FEMA framework and any UNHCR-coordinated assistance arrangements.

## Sourcing protocol when using this skill

1. **Identify the question** — what data point is needed for which Phase 1 / Phase 2 / Phase 3 element
2. **Pick the source** — use the triage table above
3. **Try web fetch first** — for ReliefWeb, UNHCR ODP, DTM, ACAPS, WHO, FEMA, NWS, and most public dashboards, web search and web fetch can pull the data directly
4. **Where authentication is required** — name the specific source and the specific data point, then ask the user to provide it. Don't fabricate.
5. **Where field observation is required** — be explicit. "This needs current ground-truth from the field — specifically, latrine count and condition at sites X, Y, Z. Without that, the WASH gap analysis is anchored on Phase 1 estimates."
6. **Always record date and source** for any number used in the analysis. The SitRep template requires source attribution.

## Data freshness and uncertainty

Stale data is not just less useful — in humanitarian contexts it can be actively misleading. A 6-week-old population figure for an active displacement may be off by a factor of 2–10x.

Default principles:
- Numbers older than 2 weeks during an acute emergency: flag as needing refresh
- Numbers older than 30 days for protracted situations: flag as potentially stale
- Always provide ranges where uncertainty is material — "between 8,000 and 15,000 displaced (DTM Round 23, 14 days old)" is more honest and operationally useful than a fake-precise single number

Tell the user when you're working with degraded data and what the implications are for their decisions.
