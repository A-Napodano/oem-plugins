# Contact Tracing Assistant

Use this when an investigation needs people who were exposed to a case found, notified, monitored and, where indicated, offered prophylaxis. It supports Step 6 (control measures now), Step 9 (implement and evaluate control) and sometimes Step 4 (case finding through contacts).

Contents: [Ground rules](#ground-rules) · [Workflow](#workflow) · [Disease parameters and the script](#disease-parameters-and-the-script) · [Place](#place-where-the-exposures-happened) · [Exposure risk tiers](#exposure-risk-tiers) · [Forms](#forms) · [Scripts to say](#what-to-say) · [Special settings](#special-settings) · [Measures of how the work is going](#measures-of-how-the-work-is-going)

## Ground rules

- **The health department decides.** Contact definitions, monitoring or quarantine lengths, exclusion rules and prophylaxis are public health decisions that depend on the disease and the jurisdiction. This assistant organizes the work and does the date arithmetic. Say so when giving dates, and point the user to their health department or medical director for the decision.
- **Disease values come from the file, not from memory.** `disease-parameters.csv` holds the incubation, infectious-period, monitoring and prophylaxis values that were read from CDC pages, each with its source and page date. Where a value is missing the file says so. Don't fill a gap from memory: tell the user it is not on file and ask them for the current guidance, or have them pass the value on the command line.
- **Contact data are patient data.** Follow "Handling case data" in SKILL.md. Use contact IDs, not names, in anything you write. Never tell a contact who the case is: say "someone you were near" and give the date and place only as far as needed to prompt memory.
- **Contacts are people, not just records.** They are often scared, may face lost work or school days, and may not want to name others. Plain language, short questions and one clear next step work better than a long script.

## Workflow

1. **Interview the case** (form A). Establish the symptom onset and anchor date, the infectious period (`--mode windows`), where the case went and who they were with in that period, and who they live with.
2. **List contacts** and put each on the contact line listing (header below). Ask about settings as well as people: household, workplace, school or childcare, transport, events, health care visits, and anyone who could not be named but was at the same place (those may need a public notice rather than individual calls).
3. **Assign each contact a risk tier** (below), using the disease's own contact definition if the health department has one.
4. **Notify and assess** (form B and "What to say"). Ask about symptoms, immune or vaccination status, and risk factors for severe disease (pregnancy, infants, immunocompromise). Check the PEP deadlines now; several close within days.
5. **Arrange PEP or other protective steps** where indicated, through a clinician. Record what was given and when.
6. **Monitor** to the end date from `--mode schedule`. Record each check-in. Any symptoms mean stop monitoring-as-usual: arrange isolation, testing and notify the health department the same day. If symptoms start sooner after the only known exposure than the disease's minimum incubation (for example, measles symptoms within 2 days), the exposure probably isn't the cause: still isolate and test, and ask about other exposures and the source.
7. **Close out** each contact when the period ends without symptoms, or move them to the case list if they become a case. A contact who becomes a case starts a new round at step 1.
8. **Review** with the investigation lead: new contacts found per case, gaps (named but unreachable), and whether the exposure sites suggest a source to feed back into Steps 5 and 7.

## Disease parameters and the script

Run from the skill folder; the script needs only Python 3.

- What is on file for a disease, with sources and gaps: `python3 scripts/contact_tracing.py --mode params --disease measles` (`--disease list` shows all keys).
- Infectious period and the window for finding contacts: `--mode windows --disease measles --anchor 2026-05-10`. Some diseases have no fixed end (varicella, pertussis, diphtheria, shigellosis); pass `--infectious-end` or the end date in the case file.
- Schedule for a whole contact list: `--mode schedule --cases cases.csv --contacts contacts.csv --as-of YYYY-MM-DD`. It shows each contact's monitoring end, the PEP deadlines, whether the exposure fell inside the infectious period (flagging ones that did not), who is due a check-in, and symptomatic contacts.
- Where exposures happened: `--mode sites --contacts contacts.csv [--cases cases.csv]` groups contacts and cases by `Exposure_Setting` (contacts) and `Site` (cases) and flags places shared by several cases, places with several symptomatic contacts, and places with many contacts. Add `--export-geo out.csv` to write a file that `scripts/geo_analysis.py` can map (needs Latitude and Longitude columns).
- For a disease with no values on file, pass `--incubation-max N` and `--monitor-days N` from the current guidance; the schedule will use them.

Read the "Monitoring basis" line before giving monitoring dates. For most diseases it is *derived*: the file uses the maximum incubation period as the monitoring length, which is a common working rule but is not a CDC-stated quarantine period. Say that when reporting the dates. Where CDC stated a length (diphtheria, pertussis in closed settings, varicella in exposed health care personnel), the basis says so.

**Fully on file** (details in the CSV): measles, mumps, rubella, pertussis, varicella, tuberculosis, hepatitis A, diphtheria, syphilis (partner lookback), shigellosis, Ebola, Crimean-Congo hemorrhagic fever. **Partly on file** (`status` = partial; some values CDC did not state on the pages read): COVID-19, influenza, anthrax, botulism, Marburg, Lassa, meningococcal disease, novel influenza A, pneumonic plague, human rabies, SARS, smallpox, tularemia, norovirus, STEC (COVID-19 now has a 2-day pre-onset lookback, the 6 feet/15 minutes contact definition and a 14-day monitoring period from the May 2021 Army toolkit, which is outdated: confirm current policy; several others were filled from the military Communicable Disease Toolkit; see the `military_toolkit` column). Anthrax, rabies and tularemia are not spread person to person, so their "contacts" are the people who shared the exposure source; the CSV says so. **Not on file**: mpox. For gaps ask the user for the current guidance.

Contact line listing header (the schedule script reads the first three columns; the rest are for the team):

```
Contact_ID,Case_ID,Last_Exposure_Date,First_Exposure_Date,Exposure_Setting,Latitude,Longitude,Risk_Tier,Age_Group,Immune_Status,Risk_Factors,Symptoms,Symptom_Onset,PEP_Given,Last_Followup_Date,Outcome,Notes
```
Case file header: `Case_ID,Disease,Anchor_Date` (optional `Infectious_End,Duration_Days,Site,Latitude,Longitude`). Use `Y/N` for Symptoms and PEP_Given. Fill First_Exposure_Date whenever a contact had repeated exposures: windows such as measles MMR (72 hours) and immune globulin (6 days) count from the first exposure, and the schedule warns when it is missing. Measles contacts who receive immune globulin are monitored 28 days instead of 21: pass `--monitor-days 28` for them.

## Place: where the exposures happened

Outbreaks cluster in place as well as time, and a contact list that records only people hides that. Ask for place at every interview, because a shared site is often the fastest route to the source and to contacts the case did not name.

1. **Case interview:** ask for every place the case spent time in during the infectious period (the `--mode windows` dates): where they slept, ate, trained, worked, travelled, and for roughly how long. Record each in the cases file's `Site` column, one row per case for the main site or extra rows for more (or keep a separate list).
2. **Contact interview:** record where the exposure happened in `Exposure_Setting`, using one consistent name per place (the script matches names ignoring case and spacing, not spelling).
3. **Run `--mode sites`.** Read the flags as prompts: a site shared by several cases may be a common source, and several symptomatic contacts at one site suggest spread there. A busy dining facility or clinic collects contacts simply because many people use it, so compare with how many people use the site before calling it a source.
4. **Go spatial when coordinates exist** (GPS from the field, or a facility's known location): `--export-geo`, then `scripts/geo_analysis.py` for a spot map, a buffer around a suspected source, hot spots or a space-time test. Read `references/gis-guide.md` (Data handling section first). Coordinates of cases and contacts are patient data: keep the files off shared drives, and do not send addresses to a geocoding service without the user's go-ahead.
5. **Act on place:** a site-wide notice or screening when the people there cannot be listed individually, environmental or food review, ventilation or cleaning, and closing or cohorting a site only on the health authority's say.

## Exposure risk tiers

A working framework, not a CDC classification. If the health department or the disease guidance defines contact categories, use those and say so.

| Tier | Typical features | Typical response (confirm with the health department) |
|---|---|---|
| High | Household or intimate contact; prolonged shared air or direct contact during the infectious period; exposure of a high-risk person (infant, pregnant, immunocompromised) | Individual notification within the day, PEP if indicated, active monitoring |
| Medium | Same room or vehicle for a shorter time; repeated brief contact; shared setting where airborne spread is possible | Individual notification, symptom check, monitoring |
| Low | Brief or distant contact; same large venue without close proximity | Information and symptom advice; no individual monitoring unless the health department says otherwise |

Setting and susceptibility move people between tiers: an unvaccinated infant in the next room is a bigger concern than a vaccinated adult sharing a car.

## Forms

### A. Case interview

```
CASE INTERVIEW - Case ID: ____  Disease: ____  Interviewer: ____  Date: ____
Interview by: [phone / in person]   Spoke with: [case / parent or guardian / proxy]
1. Symptom onset date: ____   Anchor date for this disease (e.g. rash onset): ____
2. Symptoms now and when each began: ____
3. Tested? [date, test, result]    Treated? [what, when]
4. Vaccination / immunity status for this disease: ____
5. Infectious period (from `--mode windows`): ____ to ____
6. Where was the case during that period? (home, work, school/childcare, travel, health care visits, events, worship, shops, gyms): [place, dates, times, how many people]
7. Who lives with the case? [ID, age group, immune status]
8. Who else was within the exposure distance for this disease? [list]
9. People the case can't name but who were at the same place: [site, date, time]
10. Travel in the exposure period before onset (where the case may have been infected): ____
11. Occupation or setting with high-risk people (health care, childcare, food handling, congregate living): ____
12. Is the case isolating? Barriers (housing, income, care duties): ____  Support needed: ____
13. Anyone the case does not want us to contact? Explain how contact is made without naming the case.
```

### B. Contact interview

```
CONTACT INTERVIEW - Contact ID: ____  Linked case: ____  Date: ____
1. Confirm identity (without naming the case) and best way to reach them: ____
2. Exposure: setting ____  date(s) ____  duration ____  distance/activity ____
3. Last exposure date: ____   First exposure date: ____
4. Current symptoms [none / list, onset date]:
5. Immunity: vaccination records, prior disease, date of last dose: ____
6. Risk factors: pregnancy, age under 1 or over 65, immunocompromise, other: ____
7. Others they may have exposed since (household, work, school): ____
8. Prophylaxis considered/given: ____ date ____ by ____
9. Monitoring plan (from `--mode schedule`): through ____; check-ins [daily / other] by [call / text / app]
10. What they must do if symptoms start (who to call, to stay home, to call ahead before visiting a clinic): ____
11. Needs for support (work letter, childcare, food, housing, language): ____
```

### C. Check-in log (one line per contact per check-in)

```
Contact_ID | Date | Reached? (Y/N, attempts) | Symptoms (none / describe, onset) | Temp if asked | Action | Next check-in
```
Two or three failed attempts on different days and at different times, then escalate to the lead (home visit, workplace, emergency contact), following the agency's own rule.

## What to say

Keep the words simple; adapt for age, language and literacy, and use an interpreter rather than a family member where possible.

- **Opening**: "I'm calling from [health department]. This call is private. I'd like to talk about [disease]; you may have been near someone who has it, and I want to help you stay well. Is now a good time to talk for about [X] minutes?"
- **About the exposure**: "On [date], you may have been [at place / with a person]. I can't say who, to protect their privacy." If they ask, don't confirm or deny.
- **Why it matters**: "You might get sick in the next [X] days. Most people want to know so they can protect their family." Give the actual dates from the schedule.
- **What to do**: monitoring, symptoms to watch, who to call, and that they should call ahead before going to a clinic or ER so staff can protect others. Give the PEP deadline if there is one.
- **Support**: ask what would make it hard to follow the advice, and what help is available through the health department.
- **Closing**: repeat the key date and the phone number; ask them to say it back.

Don't promise results you can't guarantee (such as "you won't get sick"), and don't give legal or work-status commitments; refer those questions to the health department.

## Special settings

- **Health care**: exposed staff and patients usually follow the facility's occupational health and infection prevention rules plus the disease guidance; loop in infection prevention before notifying. Varicella shows the pattern: CDC states daily monitoring for days 8-21 after exposure for vaccinated exposed health care personnel.
- **School or childcare**: the health department typically notifies the facility and families through a standard letter; exclusion rules vary by disease and jurisdiction. Shigellosis childcare exclusion on file is "until diarrhea has stopped".
- **Congregate living** (shelters, dormitories, barracks, correctional facilities): contacts are often whole units; plan for testing, cohorting and daily symptom screening, and tell command or facility leadership only what they need.
- **Unnamed contacts** (flights, events, public transport): the response is usually a public notice, a letter, or contact through the venue, not individual calls. Decide with the health department.
- **Military installations**: involve the installation's public health and preventive medicine staff; reportable-event rules differ (see `reportable-conditions.md` section 3). The Communicable Disease Toolkit sheets (`communicable-disease-toolkit/`) give armed-forces incubation, exclusion and prophylaxis guidance and case investigation forms for 19 conditions; the `military_toolkit` column in `disease-parameters.csv` summarizes them. Where the toolkit and CDC differ, show both and let the user's public health authority choose. The COVID-19 sheet points to a DHA contact tracing toolkit that has not been supplied.

## Measures of how the work is going

Report these in the outbreak briefing, and use the agency's own targets where it has them rather than invented ones:

- Contacts identified per case; proportion reached; time from case report to contact notification
- Proportion of contacts who completed monitoring; proportion who developed symptoms; proportion of new cases who were already known contacts (a rising share means tracing is catching spread in time)
- For PEP diseases: proportion reached inside the PEP window
- Unreachable contacts and why
