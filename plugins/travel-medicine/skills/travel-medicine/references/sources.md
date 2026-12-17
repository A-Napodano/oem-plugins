# Data sources

What each source covers, how the skill reaches it, and what to do when it cannot. Checked December 2026.

## Pulled by `fetch_travel_data.py`

| Source | What it gives | Address | Format |
|---|---|---|---|
| CDC Travelers' Health destination page | Vaccines and medicines for the destination (with CDC's wording), malaria areas, species, resistance and listed drugs, yellow fever recommendation and entry rule, other diseases with how they spread and advice, travel notices that apply, packing list link | `https://wwwnc.cdc.gov/travel/destinations/traveler/none/<slug>` | HTML. Parsed from tables `dest-vm-a` (vaccines) and `dest-od-a` (other diseases) |
| CDC Travel Health Notices | All current notices (Level 1 to 4), title, date, summary | `https://wwwnc.cdc.gov/travel/rss/notices.xml` | RSS |
| State Department travel advisories | Level 1 to 4 and the advisory text for about 220 places | `https://travel.state.gov/_res/rss/TAsTWs.xml` (first), `https://cadataapi.state.gov/api/TravelAdvisories` (fallback) | RSS / JSON |

Notes:

- **CDC robots.txt** allows `/travel` and asks for a 20-second crawl delay. The script waits 20 seconds between CDC pages. Do not loop it over the whole destination list.
- **CDC slugs** do not always match the country name (`ivory-coast`, `burma`, `hong-kong-sar`, `democratic-republic-of-congo`, `usvirgin-islands`). `assets/cdc-destinations.json` is a snapshot of `https://wwwnc.cdc.gov/travel/destinations/list`. If a name is missing, check that page and pass `--slug`.
- **CDC traveler-type views**: older CDC pages had separate views for VFR, cruise, pregnant, immunocompromised and long-term travelers. The current page has one traveler view with all rows; the clinician applies the traveler factors (see `pre-travel-consult.md`).
- **State Department JSON API** sits behind a bot check that can answer with an HTML challenge page instead of JSON. That is why the RSS feed is tried first. If both fail, open the advisories page in a browser. Do not try to get past a bot check.
- **Regional CDC notices** (for example "Diphtheria in Africa") name a region, not a country, so the notice filter can miss them. The destination page's own notice list is the better source for a given country.
- **Blocked networks**: cloud sandboxes and some government networks block `wwwnc.cdc.gov` and `travel.state.gov`. Use a browser tool to read the page, or save the CDC page and run `cdc <country> --html-file page.html`.

## Read by hand when needed (not scripted)

| Source | Use it for | Address |
|---|---|---|
| CDC Yellow Book (current edition, online) | Clinical detail behind every recommendation, vaccine schedules, malaria drug choice, special populations, post-travel evaluation | `https://www.cdc.gov/yellow-book/` |
| Yellow fever and malaria information by country (Yellow Book) | Country tables with YF requirements and footnotes, malaria by region | `https://www.cdc.gov/yellow-book/hcp/preparing-international-travelers/yellow-fever-vaccine-and-malaria-prevention-information-by-country.html` |
| WHO yellow fever country list | WHO's periodically updated list "Countries with risk of yellow fever transmission and countries requiring yellow fever vaccination" (search that title on who.int and use the newest edition) | `https://www.who.int/publications` |
| CDC rabies status by country | Whether dogs carry rabies at the destination | `https://www.cdc.gov/rabies/country-risk/index.html` |
| CDC Find a Clinic / yellow fever vaccine locations | Where to send a traveler for YF vaccine | `https://wwwnc.cdc.gov/travel/page/find-clinic` |
| ACIP vaccine recommendations | Product-specific schedules and contraindications | `https://www.cdc.gov/acip-recs/` |
| DoD Foreign Clearance Guide | Country entry and theater medical requirements for DoD travelers (access may require a government network or CAC) | `https://www.fcg.pentagon.mil/` |
| Smart Traveler Enrollment Program | Embassy alerts for the traveler | `https://step.state.gov/` |

Military medical intelligence (for example NCMI products) and combatant command force health protection orders are on government networks. The skill cannot reach them; the clinician checks them through their own channels.

## Travax

Travax (Shoreland) is a subscription travel medicine database used by many travel clinics. As checked for this skill:

- Shoreland's public pages describe a web application with traveler handouts, provider summaries and a report builder. They list a site license (about $1,025 a year on the licensing page) but **no public API, data feed or EHR integration**. Use is governed by the Travax license.
- So the skill does not call Travax and must not scrape it. That would likely breach the license and would break whenever the site changes.

Ways to use Travax with this skill anyway:

1. **Paste in.** If the clinic has a license, the clinician can run the Travax report for the trip and paste its text (or upload the PDF). Claude uses it alongside the CDC data for that patient's summary and handout, labels it "Source: Travax (licensed)", and does not save it to shared files or memory.
2. **Ask Shoreland.** If the clinic wants a true integration, ask Shoreland sales whether an API or data licensing agreement exists for enterprise or DHA customers. If one is offered, `fetch_travel_data.py` can get a `travax` subcommand behind a user-supplied key, read from an environment variable, never stored in the repo.
3. **Compare.** Where Travax and CDC differ (they sometimes do, especially on malaria and Japanese encephalitis), show both in the clinician summary and let the clinician choose.
