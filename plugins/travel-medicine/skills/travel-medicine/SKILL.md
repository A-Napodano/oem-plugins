---
name: travel-medicine
description: >
  Pre-travel consult support for a travel medicine clinic: pulls current CDC destination data (vaccines,
  malaria, yellow fever, other diseases), CDC Travel Health Notices and State Department advisories for an
  itinerary, drafts a clinician summary (vaccine plan, malaria chemoprophylaxis options, travelers' diarrhea,
  altitude, special populations, military travel), and builds an interactive, printable patient handout
  (HTML) the clinician can edit, reorder and print. Use when the user is preparing a pre-travel visit,
  asks what vaccines or malaria pills a traveler needs for a destination, wants a travel health handout or
  trip-specific patient education, mentions Travax, the CDC Yellow Book or CDC Travelers' Health, yellow
  fever certificates, travel notices, TDY/leave/OCONUS travel health, or a returning traveler's
  destination risks. Trigger on phrases like "pre-travel consult," "travel clinic," "travel handout,"
  "what shots for [country]," "malaria prophylaxis for," "yellow fever requirement," "Travax report."
---

# Travel Medicine

Turns an itinerary into two things: a **clinician summary** for the visit and a **patient handout** built from current public sources. It is a drafting aid for a licensed clinician, not a substitute for clinical judgment, the CDC Yellow Book, or the clinic's own protocols.

Paths below are relative to this skill's folder.

## Files in this skill

- `scripts/fetch_travel_data.py`: pulls live data. Subcommands `cdc`, `notices`, `advisory`, `all`. Standard library only. `--format md` gives a readable digest; JSON is the default. `--html-file` parses a saved CDC page when the network blocks wwwnc.cdc.gov.
- `scripts/build_handout.py`: `draft` (trip profile + fetched data → handout JSON) and `render` (handout JSON → one self-contained HTML file).
- `assets/handout-template.html`: the interactive handout (edit text, set each vaccine's plan, hide and reorder sections, malaria dose calendar, packing checklist, text size, print or save PDF, download an edited copy).
- `assets/trip-profile-example.json`: the trip profile format.
- `assets/cdc-destinations.json`: CDC destination names and URL slugs (snapshot; the script says when a name is not on it).
- `assets/examples/`: a Kenya example (trimmed data snapshot, handout JSON, rendered HTML). Example only: the data are out of date by design.
- `references/sources.md`: every data source, what it covers, how to reach it, and the Travax situation. Read when a fetch fails or the user asks about Travax or other sources.
- `references/pre-travel-consult.md`: the clinical reference: risk assessment, vaccine timing and accelerated schedules, malaria drug choice and schedules, travelers' diarrhea, altitude, special populations, military travel. Read for Step 3.
- `references/handout-format.md`: the handout JSON blocks and how to customize. Read before editing a handout by hand.

## Rules that do not bend

1. **Current data or none.** Destination recommendations, malaria areas, yellow fever rules, notices and advisories change. Take them from a fetch made today (or from a source the user pastes) and show the source and retrieval time. If a fetch fails, say so and send the user to the source link. Never fill a destination recommendation from memory.
2. **No patient identifiers.** Use a label such as "Traveler A". No names, dates of birth, SSN or DoD ID, or full medical history in files, handouts, or memory. Flags in the trip profile are true/false. If the user pastes identifiers, do not copy them into outputs.
3. **The clinician decides.** The draft marks each vaccine "Recommended", "Consider / discuss" or "Not needed" only as a starting point from CDC's wording. Say in the summary that the clinician must set each plan after checking the vaccine record, and that the draft never knows prior doses, contraindications or allergies.
4. **Doses live in the prescription.** The handout shows malaria pill timing, not doses. The patient's dose comes from the label. Adult doses appear only in the clinician summary, from `references/pre-travel-consult.md`, with its "verify" note.
5. **Respect licensed content.** Travax has no public API. Never scrape Travax or another subscription site, and never reproduce its text in shared files. If the user pastes a Travax report they are licensed to use, use it for that patient's summary and handout only, and say it came from Travax.
6. **Military requirements come from the military.** Theater entry requirements, the DoD Foreign Clearance Guide, combatant command force health protection orders, and service policy override CDC general advice. Flag them for the user to confirm. Do not state a specific theater requirement from memory.

## Step 1: Trip profile (infer first, ask little)

Build the profile in `assets/trip-profile-example.json` format from what the user gave. State assumptions in one line. Ask only for what changes the plan, in one message:

- Each destination: country, regions or cities, arrival and departure dates. Rural vs urban.
- Purpose: tourism, business, VFR (visiting friends and relatives), study, humanitarian or health care work, military duty (TDY, deployment, exercise) or leave.
- Activities: safari, trekking, high altitude (highest sleeping altitude), freshwater exposure, caving, animal contact, health care work, cruise.
- Traveler flags: age group, pregnant or planning pregnancy, immunocompromised, chronic conditions, military, VFR.
- Time until departure (drives accelerated schedules).

If departure is in under 2 weeks, say early which vaccines may not complete and which still help.

## Step 2: Pull current data

Run, from this folder:

```
python3 scripts/fetch_travel_data.py all "Kenya" "Tanzania" --out trip-data.json
python3 scripts/fetch_travel_data.py all "Kenya" "Tanzania" --format md
```

CDC asks for 20 seconds between page requests, so several countries take a minute. Regions and cities use their country page; check the regional detail inside it (malaria and yellow fever areas are by region and altitude).

**If the network blocks CDC or State** (common in cloud sandboxes and on some government networks):

1. Use any browser tool you have to open `https://wwwnc.cdc.gov/travel/destinations/traveler/none/<slug>` and read the page, or have the user save it and run `cdc <country> --html-file saved.html`.
2. For the State Department level, open `https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html`.
3. If nothing works, say which sources you could not reach and build the summary with those sections marked "not retrieved: check <link>".

Read every `warnings` entry. A missing table usually means CDC changed its page layout: read the page directly and tell the user the script needs an update.

## Step 3: Clinician summary

Write it in the reply (or as a document if the user asks). Use `references/pre-travel-consult.md`. Keep it scannable:

1. **Trip and risk snapshot**: itinerary, the exposures that matter, State and CDC alert levels with dates.
2. **Vaccines**: table with CDC's recommendation for this itinerary, the clinician decision points (prior doses to check, timing, accelerated options, live-vaccine spacing, contraindication flags from the traveler profile), and entry requirements (yellow fever certificate, polio documentation, meningococcal for Hajj and Umrah).
3. **Malaria**: transmission areas on this itinerary, species and resistance, CDC's listed drugs, and a short comparison for this traveler (regimen burden, trip length, pregnancy, G6PD, psychiatric history, cost, DoD policy for service members). If the itinerary is only in no-prophylaxis areas, say "bite prevention only" and why.
4. **Other prescriptions to consider**: travelers' diarrhea self-treatment, altitude illness prevention, others the itinerary calls for.
5. **Counseling points** specific to this trip (rabies and animals, freshwater, insects, road safety, sexual health).
6. **What to confirm**: items only the clinician or the unit can settle.
7. **Sources** with retrieval times.

## Step 4: Patient handout

```
python3 scripts/build_handout.py draft --trip trip.json --data trip-data.json --out handout.json
python3 scripts/build_handout.py render handout.json --out travel-health-plan.html
```

Before rendering, read `handout.json` and fix what the draft cannot know:

- Set each vaccine `status` to the clinician's plan if they told you (`given`, `recommended`, `consider`, `uptodate`, `notneeded`, `declined`) and add a `note` such as "Dose 2 due Mar 3".
- Set `malaria_drug` in the trip profile, or the drug in the `malaria_calc` block, once chosen.
- Fill the altitude medicine line, or remove it.
- Remove sections that do not fit (for example `military` for a civilian). Keep wording at about a 6th to 8th grade reading level: short sentences, plain words, "you".

Tell the user how to use the file: open it in any browser; **Edit text** to change any outlined text; **Sections** to hide or reorder; the plan dropdown in the vaccine table; **Print / save PDF** for paper; **Download copy** to keep a version with edits. Edits also persist in that browser. Nothing leaves the computer; the file makes no network calls.

If the user wants a different look or a translated version, edit the template or the JSON. See `references/handout-format.md`.

## Step 5: Returning traveler (if asked)

Use the same fetch to list what was circulating at the destination. Pair it with the exposure history (CDC's post-travel checklist is in the handout's "After you get home" section) and the CDC Yellow Book post-travel evaluation chapters. Fever after a malaria area is malaria until proven otherwise. For possible viral hemorrhagic fever exposure, follow CDC and local health department guidance before testing.

## Output checklist

- Every destination fact has a source and retrieval time, or says "not retrieved".
- No patient identifiers anywhere.
- The clinician summary lists what the clinician must confirm.
- The handout shows timing, not doses, for malaria medicine.
- Military travelers: a line telling them to confirm theater and DoD requirements.
- A one-line note that this is a drafting aid, not medical advice or official guidance.
