# travel-medicine

Pre-travel consult support for a travel medicine clinic. Give it an itinerary and it pulls **today's** CDC destination recommendations, CDC Travel Health Notices and the State Department advisory, drafts a clinician summary (vaccines, malaria chemoprophylaxis, travelers' diarrhea, altitude, special populations, military travel), and builds a **patient handout** you can edit and print.

**For:** clinicians and techs in a travel medicine or preventive medicine clinic, including military clinics seeing TDY, deployment and leave travelers.

## The handout

One self-contained HTML file. Open it in any browser, no internet needed:

- **Edit text** anywhere, set each vaccine's plan (given today, recommended, already up to date, declined…), hide or reorder sections.
- **Malaria calendar**: pick the medicine and dates; it shows when to start and the last dose. Timing only; the dose stays on the prescription label.
- Packing checklist the traveler can tick, four text sizes, clean letter-size print, and **Download copy** to keep a version with edits.

See `skills/travel-medicine/assets/examples/kenya-handout.html` (built from a December 2026 snapshot; out of date by design).

## About Travax

As of December 2026, Shoreland's public pages describe Travax as a licensed web application with no public API, data feed or EHR integration. So this plugin uses public sources instead and never scrapes Travax. If your clinic has a license, paste the Travax report for the trip and the skill will use it alongside CDC for that patient (and label it). Details and other options in `references/sources.md`.

## Try these prompts
- "Pre-travel consult: 34-year-old active duty, leave in Kenya Feb 6 to 20, safari and Mount Kenya. Make the handout."
- "What vaccines and malaria pills does someone need for 3 weeks in rural Peru and Bolivia?"
- "Build a handout for a pregnant traveler going to Mexico City and Cancún."
- "Here's the Travax report for this trip. Merge it with CDC and make the patient handout."
- "Returning traveler from Ghana with fever. What was circulating there?"

## What's inside
- `scripts/fetch_travel_data.py` (standard library): CDC destination page, CDC notices, State Department advisory. JSON or Markdown. Parses a saved CDC page when the network blocks CDC.
- `scripts/build_handout.py` (standard library): draft the handout from the data, then render it.
- `assets/handout-template.html`: the interactive handout.
- `references/pre-travel-consult.md`: vaccine timing and accelerated schedules, malaria drug comparison with DoD policy, travelers' diarrhea, altitude, special populations, military travel.
- `references/sources.md`: every source, how it is reached, and the Travax situation.

## Limits
- A drafting aid for a licensed clinician, not medical advice or official guidance. The draft does not know the traveler's vaccine record, allergies or contraindications.
- Destination data are only as current as the last fetch. Some networks (including cloud sandboxes and some government networks) block CDC and State Department sites; the skill then asks you to open the page in a browser.
- No patient identifiers: use "Traveler A".
- Military theater requirements come from your unit, the DoD Foreign Clearance Guide and the combatant command; the skill only reminds you to check.

## Feedback wanted
- Does the clinician summary match how you run a pre-travel visit?
- Is the handout the right length and reading level for your patients? Which sections would you cut or add?
- Would your clinic use the edit and download features, or print straight away?
- Does your clinic have Travax, and would pasting a report in be useful?
