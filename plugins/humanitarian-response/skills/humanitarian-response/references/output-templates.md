# Output Templates and Formatting Conventions

Read this during Phase 4 reporting. Each output below is anchored in real conventions used by OCHA, clusters, and humanitarian agencies. Match these patterns — they're what coordinators and leadership expect to see.

## OCHA Situation Report (SitRep) — full convention

The OCHA SitRep is the standard format for sharing situation updates across the humanitarian community. Real OCHA SitReps follow a consistent structure. Use this:

### Header

```
[COUNTRY/AREA]: [HAZARD/SITUATION NAME]
Situation Report No. [N]
[Reporting Period: DD MMM YYYY – DD MMM YYYY]
Issued: DD MMM YYYY
```

### Highlights (bottom-line-up-front)

3–6 bullets, each one sentence, surfacing what a busy reader needs to know in 30 seconds. Lead with the most urgent operational fact, not the most dramatic number.

Example pattern:
- [X people] now affected in [areas], up from [Y] reported in SitRep #[N-1]
- [Specific critical gap, e.g., "WASH services have collapsed in three districts; cholera risk is elevated"]
- [Specific access or operational constraint]
- [Specific protection concern]
- [Funding or coordination ask]

### Key Figures table

A compact table — typically:

| Figure | Number | Source |
|---|---|---|
| People affected | | |
| People in need | | |
| People displaced | | |
| (For refugee responses) Refugees / asylum-seekers | | |
| People targeted for assistance | | |
| People reached | | |
| Funding requirements (USD) | | |
| Funding received (USD, %) | | |

### Situation Overview

1–2 paragraphs of narrative. What happened, where, who is affected, how, and what's the trajectory. Refer back to highlights but with more detail. Note any major changes from previous SitReps.

### Humanitarian Needs and Response

Organized by sector / cluster. For each engaged cluster, a subsection containing:

- **Needs** — current state, key gap, prioritization
- **Response** — what's been done since last SitRep, by whom
- **Gaps and constraints** — funding, access, supply, partner capacity
- **Priority next steps** — for the coming reporting period

Sectors typically appear in this order in OCHA SitReps:
1. Protection (Child Protection, GBV, HLP, Mine Action sub-sections as relevant)
2. Food Security
3. Nutrition
4. Health
5. WASH
6. Shelter / NFIs / CCCM
7. Education
8. Logistics / ETC (often combined as a brief enabler section)
9. Multi-sector cash (where relevant)
10. Early Recovery

For mixed responses with refugees and IDPs, separate sections or clear sub-sections may be needed.

### Coordination

Brief note on coordination architecture: HCT / RCM, ICCG, sector working groups, joint analyses underway, AAP arrangements, government coordination interface.

### Funding

Status of HRP / Flash Appeal / RRP. Key gaps. Major recent contributions.

### Contacts

Information Management focal point, Cluster Coordinators, OCHA Head of Office. Names, titles, contact details (emails, phones).

### Background

Optional final section providing crisis context for new readers. One short paragraph.

---

## Cluster Report — convention

A cluster report is tighter than a SitRep, focused on a single sector. Format:

```
[COUNTRY]: [CLUSTER] Cluster Update
[Reporting period]
[Date issued]
```

### Sections

1. **Situation in [sector]** — current state, trends since last update
2. **Sectoral indicators** — table of key indicators against Sphere or cluster-specific minimums
3. **Response** — partner activities, geographic coverage, beneficiary reach
4. **Gaps** — by geography, sub-population, intervention type
5. **Coordination** — meetings held, decisions taken, AoR sub-clusters engaged
6. **Cross-cutting** — Protection, AAP, Gender, Disability, Environment as they intersect this sector
7. **Priorities for the next period**
8. **Annexes** — partner 4W, indicator detail, maps

The Protection cluster's reports specifically include sub-sections for each AoR (CP, GBV, HLP, Mine Action) where active.

---

## One-page Executive Summary — for leadership

Tightest of the three. Designed for a senior decision-maker who has 90 seconds. Format:

```
[COUNTRY/SITUATION] — Executive Summary
Date: [DD MMM YYYY]
Prepared by: [Name/Function]

THE ASK: [One line — what decision do you need from leadership? Funding? 
Authorities engagement? Resource reallocation? Approval of strategy?]

SITUATION: [3–4 lines max. What happened. Who is affected (numbers). 
Trajectory.]

CRITICAL NEEDS: [3 bullets max. The most urgent gaps requiring 
leadership awareness or action.]

RESPONSE STATUS: [3 bullets max. What's mobilized. What partners. 
Coordination state.]

DECISION POINTS: [Specific decisions sought, with deadlines. 
This section tells leadership what they need to do.]

RISKS IF NOT ADDRESSED: [What happens if the ask is not granted. 
Quantified where possible — mortality risk, scale, timeframe.]
```

The "ASK" goes at the top, not the bottom. Senior leaders often don't read past the first paragraph. If your ask is buried at the end, you've failed the format.

---

## Style and tone

Across all three outputs:

- **Use SADD** — sex- and age-disaggregated data — wherever possible
- **Cite sources** for numbers (date and source minimum)
- **Be honest about uncertainty** — "estimated 12,000–18,000" with source beats fake precision
- **Avoid jargon overload** — even SitReps written for cluster coordinators benefit from clear language
- **Use active voice** for response actions ("UNHCR distributed 4,000 NFI kits", not "4,000 NFI kits were distributed")
- **Quantify where you can** — gaps in scale and people, not just descriptive
- **Plain numbers** — write "12,000" not "twelve thousand" in tables; use commas as thousands separators

---

## Formatting protocol for this skill

When producing Phase 4 outputs, save each as a separate markdown file in `/mnt/user-data/outputs/`:

- `[country]-sitrep-[date].md` — the OCHA-aligned SitRep
- `[country]-[cluster]-update-[date].md` — one per cluster as needed
- `[country]-exec-summary-[date].md` — the one-page executive summary

Then call `present_files` with all three filepaths so the user can download and distribute them. Do not embed the full SitRep in the chat as inline text — it's a deliverable, not conversational content.

---

## Worked example — SitRep highlights for a refugee camp cyclone

Illustrative, to anchor the format:

> **Highlights**
> - Cyclone Bhola made landfall on 14 April, directly impacting Cox's Bazar refugee camps; an estimated 280,000 of the 920,000 registered refugees in 14 sites have suffered shelter damage or destruction.
> - WASH services have been severely disrupted across 9 camps; 60 latrines collapsed and 4 water network sections were damaged, raising AWD risk in the next 7–14 days.
> - Three child-friendly spaces and two women's centres are non-operational; GBV referral pathways disrupted in the worst-affected camps.
> - Lead agencies are mobilizing pre-positioned NFI and shelter kits; UNHCR-led Refugee Coordination forum convened daily; Bangladesh government coordination via RRRC.
> - **Funding ask:** USD 38M needed in next 30 days for shelter restoration, WASH rehabilitation, and protection scale-up; USD 12M currently mobilized.

This is the model — concrete numbers, the operational implications, the ask. Mirror this density and specificity in actual outputs.
