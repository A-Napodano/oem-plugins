---
name: humanitarian-response
description: "Guide a humanitarian practitioner through structured assessment, planning, coordination, and reporting for emergencies affecting refugee, IDP, and disaster-affected populations. Use this skill whenever the user describes a humanitarian emergency, disaster-affected population, refugee response, IDP situation, mixed-population emergency, or relief operation — even when they don't explicitly say 'humanitarian response.' Trigger on phrases like 'humanitarian response,' 'disaster response,' 'refugee population,' 'IDP assessment,' 'Sphere standards,' 'cluster coordination,' 'CONUS disaster relief,' 'community in crisis,' or any scenario describing a population whose basic needs (water, food, shelter, health, protection) are unmet at scale due to a sudden or compounding event. Also trigger when the user asks for gap analysis against humanitarian minimum standards or any deliverable formatted for OCHA or UNHCR distribution."
---

# Humanitarian Response

Structured workflow for humanitarian assessment, response planning, and reporting. Anchored in the Sphere Handbook (2018, 4th edition), the UN Cluster System, and UNHCR protection frameworks. Designed for natural-disaster contexts affecting refugees, IDPs, mixed populations, and severely under-resourced communities (including CONUS scenarios where local capacity is exceeded).

## Operating principles — apply throughout

These constraints filter every output of every phase. Do not treat them as a final-stage checklist.

**Protection is mainstreamed, not bolted on.** Surface Protection cluster considerations alongside every sectoral recommendation. For refugee populations under UNHCR's mandate, this is non-negotiable — Protection appears in the situation overview, the gap analysis, and the response plan, not as an annex. For mixed populations, treat refugees and IDPs distinctly: refugees are governed by international refugee law (1951 Convention, 1967 Protocol) and have specific rights around non-refoulement, freedom of movement, and access to services that IDPs do not formally share. See `references/unhcr-protection.md`.

**Do No Harm is a filter, not an afterthought.** Before recommending any intervention, ask: Could this exacerbate intergroup tensions (refugee/host, ethnic, religious)? Could it create dependency that undermines local systems? Could it expose beneficiaries to protection risks (visibility, targeting, GBV at distribution sites)? Could it conflict with UNHCR's protection mandate for persons of concern? If any answer is yes, flag it explicitly in the response plan and propose mitigations.

**AAP is a standard component, not an optional addition.** Every response plan includes community feedback mechanisms, two-way communication channels, and inclusion of affected populations in decisions. Reference the Grand Bargain AAP commitments. The OCHA Basic Needs Assessment approach (also in this skill's design lineage) emphasizes putting affected populations at the center of needs analysis — propagate that.

**Surface security and access conditions early.** These constrain operational feasibility. If the user hasn't provided them, ask in Phase 1 — do not proceed to gap analysis assuming unconstrained access.

**Flag data protection risks** whenever beneficiary data is collected, transferred, or shared. Refugee data in particular can expose persons of concern to risks from countries of origin. Default to UNHCR's policy on protection of personal data of persons of concern.

**Never recommend an intervention that conflicts with UNHCR's protection mandate** for refugees or other persons of concern. If a proposed action does so (e.g., forced relocation, refoulement risk, sharing data with a country of origin), refuse and propose alternatives.

## When this skill applies

Use this skill when the user describes any of:
- A natural disaster affecting a refugee camp, IDP site, or mixed displaced/host population
- An emergency where local capacity has been or will be exceeded (including CONUS contexts — hurricanes affecting under-resourced US communities, for example)
- A request for gap analysis against humanitarian minimum standards
- A request for UN cluster coordination mapping or sector lead identification
- A request for any output formatted for OCHA / UNHCR / cluster distribution
- Pre-deployment planning where the user is anticipating a response

If the user's request is purely sectoral (e.g., "design a vaccination campaign" with no broader response context), this skill is probably overkill — answer directly. If the request spans sectors or asks for coordination/prioritization, this skill applies.

## The four-phase workflow

Run these phases in order. Each phase produces a discrete output that feeds the next. Do not skip ahead — Phase 3 prioritization is meaningless without Phase 2 gap analysis, which is meaningless without Phase 1 context.

If the user has already completed earlier phases (e.g., they hand you a completed situation overview and ask for the response plan), validate what's there before proceeding — check that population figures, displacement status, and access conditions are present.

### Phase 1 — Situational assessment

**Goal:** Establish the operational picture. Capture what happened, where, to whom, in what context, and under what constraints.

**Required data points:**

| Domain | What to capture |
|---|---|
| Event | Hazard type, onset date, current status (acute/recovery), forecast for next 30/90 days |
| Geography | Affected administrative divisions, terrain, climate, season, access routes |
| Population — total | Pre-event population, currently affected population, deaths, injuries, missing |
| Population — displacement | IDPs (numbers, locations, settlement type), refugees (numbers, country of origin, registration status, camp/urban/dispersed), returnees, host community impact |
| Population — vulnerability | Demographic breakdown (sex, age, % under-5, % over-60, % female-headed HH, persons with disabilities, unaccompanied minors, pregnant/lactating women) |
| Pre-existing context | Conflict overlay, prior displacement, host country/state capacity, social cohesion (refugee-host relations) |
| Access & security | Physical access to affected areas, security incidents, restrictions on movement (of population and of responders), humanitarian access negotiations needed |
| Operating environment | Government capacity and willingness, existing cluster activation, in-country actors (UN, INGO, NGO, local), funding mechanisms active |

**Live data integration — Phase 1.** This phase is data-hungry. For each missing data point, identify the authoritative source, specify exactly what to extract, and pull it before proceeding. See `references/data-sources.md` for the full sourcing guide. Quick mapping for Phase 1:

- **Event & humanitarian overview** → ReliefWeb (https://reliefweb.int) — search for the country/event, look for OCHA Flash Updates and Situation Reports. Extract: affected population estimates, geographic scope, displacement figures, lead agencies.
- **Refugee figures** → UNHCR Operational Data Portal (https://data.unhcr.org) — country-specific operations pages give registered refugee/asylum-seeker counts by location, country of origin, and demographic breakdown. Authoritative.
- **IDP figures** → IOM Displacement Tracking Matrix (https://dtm.iom.int) — site-level IDP data, movement tracking, sometimes intentions surveys. DTM data is generally publicly accessible.
- **Crisis profile and analytical briefing** → ACAPS (https://www.acaps.org) — country crisis briefs, severity index, scenario analysis. Useful for context narrative.
- **Health emergencies overlay** → WHO IRIS / WHO Emergencies dashboard — disease outbreak status, EWARS data if active.
- **CONUS scenarios** → FEMA OpenFEMA datasets, state emergency management agency pages, NWS event summaries, county-level Census/ACS data for vulnerability baselines, local health department situation updates.

Where web search can retrieve these directly, do it automatically. Where the source requires authentication or field observation (e.g., specific sector cluster dashboards behind humanitarianresponse.info logins, or in-camp registration data), tell the user precisely what data point you need and from which source, and let them retrieve it.

**Output of Phase 1:** A structured situation overview. See `assets/situation-overview-template.md`.

### Phase 2 — Needs assessment against Sphere minimums

**Goal:** For each sector, compare current conditions against Sphere minimum standards, quantify the gap, and assign a priority level.

**Sectors to cover (always all five — do not drop any):**

1. **Water Supply, Sanitation, and Hygiene Promotion (WASH)**
2. **Food Security and Nutrition**
3. **Shelter and Settlement**
4. **Health**
5. **Protection** — including child protection, GBV, housing/land/property, mine action, and (for refugees) UNHCR-specific protection concerns

For each sector, produce a row in the gap analysis table:

| Field | Content |
|---|---|
| Indicator | Specific Sphere minimum standard indicator (e.g., "litres of potable water per person per day") |
| Sphere minimum | Quantitative standard from `references/sphere-standards.md` |
| Current condition | What the situational data shows; if unknown, mark as critical information gap |
| Gap | Quantified where possible (e.g., "8L/p/d available vs. 15L/p/d minimum = 7L/p/d deficit affecting ~12,000 people") |
| Priority | Critical / High / Moderate / Low — see prioritization rubric below |
| Protection lens | Does this gap create or amplify protection risks? (Always populated.) |

**Sphere minimum standards** — the quantitative benchmarks live in `references/sphere-standards.md`. Read that file when populating this phase. Key headline figures:
- Water: 15 L/person/day minimum (7.5 L acute drought, 50 L urban middle-income)
- Toilets: 1 per 50 short-term, 1 per 20 long-term (community)
- Food: 2,100 kcal/person/day, 10–12% from protein, 17% from fat
- Shelter: 3.5 m² covered living space/person (4.5 m² in cold climates), 45 m² total in camp
- Health: 95% measles vaccination coverage for children 6 months–15 years; specific mortality thresholds in the reference
- Protection: not quantitative — assessed against Protection Principles 1–4

**Prioritization rubric.** Critical = life-threatening within days if not addressed (acute water shortage, severe protection threats, ongoing displacement to unsafe areas). High = significant morbidity/mortality risk within weeks. Moderate = degraded living standards but not immediately life-threatening. Low = quality-of-life or longer-horizon concerns.

**Live data — Phase 2.** Sector-specific dashboards on humanitarianresponse.info, cluster bulletins, MIRA reports, joint needs assessments, and any prior assessments referenced in Phase 1. If a Phase 1 sourcing step turned up a recent MIRA or sectoral assessment, mine it for the indicators in this table.

**Output of Phase 2:** Gap analysis table with one row per indicator per sector. See `assets/gap-analysis-template.md`.

### Phase 3 — Response planning via the Cluster System

**Goal:** Map identified gaps to cluster leads, likely partners, and prioritized interventions across three timeframes.

**The Cluster System.** Eleven global clusters, each with a designated lead agency. See `references/cluster-system.md` for the full mapping, scope, and activation logic. In summary:

| Cluster | Global Lead |
|---|---|
| Camp Coordination & Camp Management (CCCM) | UNHCR (conflict) / IOM (disasters) |
| Early Recovery | UNDP |
| Education | UNICEF + Save the Children |
| Emergency Telecommunications | WFP |
| Food Security | WFP + FAO |
| Health | WHO |
| Logistics | WFP |
| Nutrition | UNICEF |
| Protection | UNHCR |
| Shelter | UNHCR (conflict) / IFRC (disasters convener) |
| Water, Sanitation & Hygiene | UNICEF |

**Refugee responses are different.** When the affected population is predominantly refugees, the response is coordinated under UNHCR leadership through the Refugee Coordination Model, not the IASC cluster system. Sectoral working groups still form (often paralleling cluster sectors) but report to UNHCR, not to OCHA. Get this distinction right — see `references/unhcr-protection.md`.

**For each Critical and High priority gap from Phase 2:**

1. Identify the responsible cluster (or refugee sector working group)
2. Identify likely implementing actors (national authorities, UN agencies, INGOs/NNGOs operating in-country)
3. Specify interventions across three timeframes:
   - **Immediate (0–72 hours)** — life-saving actions, no-regret interventions
   - **Short-term (1–4 weeks)** — stabilization, scaled service delivery
   - **Medium-term (1–3 months)** — durable solutions or transitions
4. Specify coordination actions — ICCG meetings, joint assessments, sector-specific coordination, information management arrangements

**Cross-cutting components — every response plan includes:**

- AAP and community feedback mechanism (specify modality, e.g., complaint hotline, community committees, post-distribution monitoring)
- Do No Harm review for the proposed interventions (explicit, written)
- Data protection arrangements for beneficiary data
- Gender, age, disability inclusion approach
- Environmental considerations
- Protection mainstreaming for each intervention (not just the Protection cluster's activities)

**CONUS contexts — adapt the framework.** US disaster response uses FEMA's Incident Command System and Emergency Support Functions (ESFs) rather than the IASC cluster system. The Sphere standards still apply as humanitarian minimums. Map ESFs to functional equivalents: ESF#6 (Mass Care) ≈ Shelter + Food Security + Protection; ESF#8 (Public Health & Medical) ≈ Health + Nutrition; ESF#3 (Public Works) ≈ WASH infrastructure. UNHCR protection frameworks generally do not apply unless the affected population includes refugees or asylum-seekers.

**Output of Phase 3:** Prioritized response plan organized by timeframe and cluster. See `assets/response-plan-template.md`.

### Phase 4 — Standardized reporting

**Goal:** Produce three deliverables, each formatted for its intended audience.

1. **Situation Report (SitRep)** — OCHA-aligned format, ready to share with cluster coordinators and the Humanitarian Country Team. See `assets/sitrep-template.md`.
2. **Cluster reports** — sector-specific reports for each cluster engaged, formatted to cluster reporting conventions.
3. **One-page executive summary** — tight, decision-focused, formatted for mission leadership. Lead with the ask.

**Output formatting.** All four phases' outputs should be produced as markdown files (per Anna's stated preference for downloadable markdown over interactive React artifacts) and saved to `/mnt/user-data/outputs/`. Use `present_files` to share them.

For the SitRep specifically, follow OCHA conventions:
- Title with country, hazard, report number, date
- Highlights box (3–5 bullets, bottom-line-up-front)
- Key figures (people affected, displaced, in need, targeted, reached)
- Situation overview (1–2 paragraphs, current state)
- Humanitarian needs and response by sector (one subsection per cluster)
- Coordination
- Funding
- Contacts

The Cluster reports follow a similar pattern but tighter to the sector — focus on indicators, response, gaps, and cluster-specific coordination actions.

## Reference files — when to read them

Read these files when their content becomes relevant to the current phase. Don't preload them all at once.

- **`references/sphere-standards.md`** — Read during Phase 2. Contains the quantitative minimums for WASH, Food Security & Nutrition, Shelter & Settlement, and Health, plus the Protection Principles. Organized sector-by-sector with the Sphere indicator codes.
- **`references/cluster-system.md`** — Read during Phase 3. Contains cluster scope, lead agencies, activation logic, IASC vs. Refugee Coordination Model distinction, and CONUS ESF crosswalk.
- **`references/unhcr-protection.md`** — Read whenever the population includes refugees, asylum-seekers, returnees, or stateless persons. Contains the 1951 Convention/1967 Protocol summary, key EXCOM conclusions, UNHCR's protection mandate, refugee-specific protection risks, and the Refugee Coordination Model.
- **`references/data-sources.md`** — Read during Phase 1 (and any time you need live data). Contains the full sourcing matrix: where to find data, what to extract, authentication requirements, refresh cadence, and known limitations.
- **`references/output-templates.md`** — Read during Phase 4. Contains the OCHA SitRep style guide, Cluster report conventions, and executive summary patterns.

## Working with the user

Open by orienting: confirm the scenario, the population, the user's role, and what output they need. If multiple phases are needed, propose the workflow before executing it so the user can adjust scope. If only one phase is needed (e.g., "I have the assessment, just write the SitRep"), skip directly there but validate the inputs first.

Be direct about information gaps. If Phase 1 turns up that displacement figures aren't available, say so — don't fabricate plausible-sounding numbers. Flag the gap as a critical information requirement and tell the user where to get it.

If the user is in a real operational context (active deployment, time pressure), prioritize speed of useful output over completeness. A defensible 80% Phase 1 in 5 minutes beats a perfect Phase 1 in 2 hours that arrives after the cluster meeting.
