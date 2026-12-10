# GIS Guide for Field Epidemiology Investigations

Reference guide for `geo_analysis.py` — covering decision logic, US vs. international
workflow paths, statistical interpretation, output descriptions, and offline strategies.

## Data handling (read before running anything)

Case locations are identifiable health information. Before using the scripts:

- **Geocoding uploads addresses.** `--mode geocode` sends each case's street address to an
  outside service (US Census Geocoder, or the public OpenStreetMap Nominatim server). Confirm the
  investigating agency allows that, or skip it and use GPS coordinates collected in the field
  (`--lat-col/--lon-col`). Never send names or anything beyond the address fields.
- **The geocoded CSV holds addresses plus coordinates.** Store it where the line listing is stored.
- **Spot-map popups show only the case ID by default.** Add fields deliberately with
  `--popup-cols`. Do not email or post a map or GeoJSON file that contains home locations outside
  the response team; for briefings, use tract- or district-level maps instead of points.
- **Do not upload the GeoJSON to consumer map tools** (for example Google My Maps).
- **Point maps stay inside the response team and the owning health authority.** For anyone else (restaurant owner, facility, media), use the aggregate material described in SKILL.md instead.
- Small counts per area can re-identify people. Before sharing outside the team, merge or suppress areas with fewer than 5 cases (or the agency's own threshold) and say so on the map.

## Table of Contents
1. [Quick Decision Guide](#1-quick-decision-guide)
2. [Prerequisites & Installation](#2-prerequisites--installation)
3. [US Investigation Workflow](#3-us-investigation-workflow)
4. [International Investigation Workflow](#4-international-investigation-workflow)
5. [Geocoding in Detail](#5-geocoding-in-detail)
6. [Spot Maps](#6-spot-maps)
7. [Administrative Unit Analysis](#7-administrative-unit-analysis)
8. [Buffer Analysis](#8-buffer-analysis)
9. [Spatial Cluster Detection (LISA)](#9-spatial-cluster-detection-lisa)
10. [Space-Time Cluster Detection (Knox Test)](#10-space-time-cluster-detection-knox-test)
11. [Integration with the 10-Step Framework](#11-integration-with-the-10-step-framework)
12. [Offline & Resource-Limited Field Use](#12-offline--resource-limited-field-use)
13. [Output Files Reference](#13-output-files-reference)
14. [Interpreting Results](#14-interpreting-results)
15. [Data Sources](#15-data-sources)

---

## 1. Quick Decision Guide

```
Do you have coordinates (lat/lon) already?
  YES → Skip geocoding; use --lat-col / --lon-col in all modes
  NO  → Run --mode geocode first

Is this a US investigation?
  YES → --mode tract_join  (Census tract boundaries + ACS population)
  NO  → --mode admin_join  (GADM boundaries, any country)

Do you suspect a specific point source (well, restaurant, facility)?
  YES → --mode buffer  (attack rate inside vs. outside a radius)

Do you see geographic clustering on the spot map?
  YES → --mode cluster  (LISA hot-spot detection)

Do you suspect person-to-person transmission or a time-limited exposure?
  YES → --mode spacetime  (Knox test for space-time interaction)

Are you in a resource-limited field setting without internet?
  → See Section 12: Offline & Resource-Limited Field Use
```

---

## 2. Prerequisites & Installation

### Python dependencies
```bash
python3 -m venv ~/.venvs/field-epi && source ~/.venvs/field-epi/bin/activate
pip install pandas numpy geopandas folium geopy libpysal esda shapely requests
```

### Test status

All seven modes have now been run end to end (December 2026) on invented data, in a clean virtual environment:

- `geocode` (Census): 3 of 5 well-known Baltimore public-building addresses matched with plausible coordinates; a made-up address correctly did not match. `geocode --geocoder nominatim` matched a landmark and not a nonsense string.
- `tract_join`: downloaded the Maryland tract file (about 11 MB, cached under `~/.cache/field_epi_gis_cache`), assigned points to tracts, and wrote the table and map. Attack rates need a population source: see below.
- `admin_join`: downloaded Luxembourg GADM level 2 (about 22 KB) and counted points per unit correctly.
- `spotmap`, `buffer`, `cluster`, `spacetime`: ran after the fixes below.

Problems found by this testing and fixed:

1. **"suspect" was not counted as a case** in tract/admin joins, buffer analysis and map colors (only "suspected" was recognised), although the rest of the skill uses "suspect". Any classification starting with confirm, probable or suspect now counts; "not a case" and anything unrecognised do not.
2. **ZIP codes lost leading zeros** when geocoding (02134 became 2134 and would not match). The input is now read as text.
3. **`--denominator-source census` fails silently without a key**: the Census API now redirects to a "Missing Key" web page. The script now says so and offers `--census-key` (free key from the Census Bureau, or the `CENSUS_API_KEY` environment variable) or `--population-file` (CSV with columns `GEOID,population`). The key path itself was not tested because no key was available; the population-file path was.

Treat results from invented points as proof the code runs, not as proof the maps are right for a real investigation: check a few cases against their known locations.

### Verify installation
```bash
python3 -c "import geopandas, folium, geopy, libpysal, esda, shapely; print('All OK')"
```

### Coordinate Reference Systems (CRS) used
- **EPSG:4326** (WGS84): standard GPS coordinates (lat/lon degrees) — all inputs and outputs
- **EPSG:3857** (Web Mercator): used internally for meter-accurate distance calculations
- **EPSG:3395** (World Mercator): alternative projection for high-latitude work

The script handles CRS transformations automatically. Always collect GPS coordinates in
WGS84 (standard for all GPS devices, smartphones, and KoBoToolbox/ODK Collect).

---

## 3. US Investigation Workflow

### Recommended sequence
```
1. geocode  → converts addresses to lat/lon using Census Geocoder
2. spotmap  → visualize case distribution
3. tract_join → attack rates by Census tract + choropleth
4. buffer   → (if point source suspected) test radius hypothesis
5. cluster  → (if clustering visible) Moran's I + LISA hot spots
6. spacetime → (if P2P transmission suspected) Knox test
```

### US geocoding: Census Geocoder API
- **Free**: no API key, no account required
- **Accuracy**: matches to Census address features (MAF/TIGER database)
- **Batch limit**: up to 10,000 addresses per request
- **Required fields**: Street address, City, State, ZIP code
- **Unmatched addresses**: appear in console with suggestions; try ZIP correction or abbreviation
- **Offline**: Falls back automatically; use pre-geocoded CSV with GPS coordinates

### Census tract boundaries
- Downloaded dynamically from Census TIGER/Line (2022 vintage)
- Cached locally at `~/.cache/field_epi_gis_cache/` after first download
- State FIPS codes: MD=24, VA=51, DC=11, NY=36, TX=48, CA=06, FL=12, GA=13, PA=42
- Full list: https://www.census.gov/library/reference/code-lists/ansi/ansi-codes-for-states.html

### Population denominators
- Source: ACS 5-year estimates (variable B01001_001E = total population)
- Free, no API key required for most variables
- Enables calculation of attack rates per 1,000 population by tract
- Use `--denominator-source census` with a free Census API key (`--census-key`), or `--population-file` with your own GEOID,population CSV

---

## 4. International Investigation Workflow

### Recommended sequence
```
1. geocode (--geocoder nominatim) → OR supply pre-collected GPS coordinates
2. spotmap  → visualize case distribution
3. admin_join → attack rates by administrative unit (GADM)
4. buffer   → (if point source suspected) test radius hypothesis
5. cluster  → Moran's I + LISA hot spots
6. spacetime → Knox test for space-time clustering
```

### International geocoding: Nominatim (OpenStreetMap)
- **Free**: no API key required; attribution to OpenStreetMap required in publications
- **Rate limit**: 1 request/second (enforced by script to comply with OSM terms)
- **Accuracy**: highly variable — excellent in cities, poor in rural areas without OSM coverage
- **Best practice**: Provide the most specific address available; include district/LGA/region name
- **Speed**: ~1.1 seconds per address; 100 addresses ≈ 2 minutes
- **Offline**: Not available without internet; pre-collect GPS coordinates in the field

### GADM administrative boundaries
- **Coverage**: All countries, levels 0 (national), 1 (state/province), 2 (district/county)
- **Source**: gadm.org / UC Davis (free for non-commercial use)
- **Format**: GeoJSON downloaded dynamically; cached locally after first download
- **Cache location**: `~/.cache/field_epi_gis_cache/gadm_{ISO3}_{level}.gpkg`
- **ISO 3166-1 alpha-3 codes**: NGA (Nigeria), COD (DRC), HTI (Haiti), SLE (Sierra Leone),
  ETH (Ethiopia), SDN (Sudan), AFG (Afghanistan) — full list: iso.org/iso-3166-country-codes.html

### Pre-downloading boundaries for offline use
```bash
# Download and cache before going to field:
python3 geo_analysis.py --mode admin_join --input dummy.csv \
    --country-code NGA --admin-level 2 --lat-col Latitude --lon-col Longitude

# Or download directly:
curl -o ~/.cache/field_epi_gis_cache/gadm_NGA_2.json \
    "https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_NGA_2.json"

# Then use offline:
python3 geo_analysis.py --mode admin_join --input linelist.csv \
    --boundary-file ~/.cache/field_epi_gis_cache/gadm_NGA_2.json \
    --lat-col Latitude --lon-col Longitude
```

---

## 5. Geocoding in Detail

### Input CSV format requirements

**US (Census Geocoder):**
```
Case_ID,Age,...,Address,City,State,ZIP,...
001,...,123 Main St,Baltimore,MD,21201,...
```

**International (Nominatim):**
```
Case_ID,Age,...,Address,...
001,...,"Agege Market Road, Agege, Lagos",...
```

**Pre-geocoded (skip geocoding entirely):**
```
Case_ID,Age,...,Latitude,Longitude,...
001,...,39.2904,-76.6122,...
```

### Geocoding accuracy tiers

| Method | Typical accuracy | Use when |
|---|---|---|
| Census Geocoder | ±10–50m (rooftop/parcel) | US investigations with street addresses |
| Nominatim (urban) | ±50–200m | International, urban areas with good OSM coverage |
| Nominatim (rural) | ±500m–5km | International, rural; validate against local knowledge |
| GPS device/mobile | ±3–10m | Always preferred when available in the field |
| Village/town centroid | ±1–10km | Last resort; document as centroid approximation |

### When geocoding accuracy matters
- **Buffer analysis**: Use GPS coordinates when buffer radius < 500m
- **Tract/admin joins**: Centroid-level accuracy is sufficient for administrative joins
- **LISA clustering**: Grid cell size should be ≥ 2× geocoding accuracy
- **Knox test**: Spatial threshold should be ≥ 3× geocoding accuracy

---

## 6. Spot Maps

### Output: `*_spotmap.html`
Interactive HTML map that opens in any browser. No server required.

### Features
- **Individual case markers**: Color-coded by classification (Confirmed=red, Probable=orange, Suspected=yellow)
- **Popup**: Click a marker to see the case ID (default) or the columns you pass with `--popup-cols`
- **Cluster layer**: Toggle to MarkerCluster view for large outbreaks (hides individual markers above zoom threshold)
- **Heatmap layer**: Kernel density heatmap — useful for identifying high-density areas
- **Case count banner**: Total N + classification breakdown at top of map
- **Legend**: Classification color guide at lower left

### GeoJSON sidecar: `*_spotmap.geojson`
Automatically generated alongside the HTML map. Import into:
- **QGIS**: Layer > Add Layer > Add Vector Layer → select .geojson
- **ArcGIS**: Add Data → browse to .geojson

### When to generate the spot map
- After Step 4 (Identify and Count Cases): initial spatial orientation
- After every significant case-finding expansion: track spread in real time
- Before building any choropleth or cluster map: always visualize raw case locations first

---

## 7. Administrative Unit Analysis

### Census Tract Join (US): `--mode tract_join`

**What it produces:**
- Table: tract name, case count, population (if ACS loaded), attack rate per 1,000
- Choropleth HTML map with two layers: case counts + attack rates (toggle in layer control)
- CSV: tract-level results for further analysis

**Interpreting the choropleth:**
- Yellow-orange-red gradient: progressively higher case counts or attack rates
- Hover over any tract to see name + value
- Switch between "Cases per tract" and "Attack Rate per 1,000" layers in top-right control

**Caveats:**
- Census tracts vary widely in population (avg ~4,000 people)
- High-density urban tracts have many residents; rural tracts cover large areas with few people
- Attack rate per 1,000 accounts for this; use it when populations differ substantially across tracts

### GADM Admin Join (International): `--mode admin_join`

**Admin levels:**
- Level 1: State/province/region — use for national-level investigations
- Level 2: District/county/LGA — preferred for localized outbreak investigations

**When to use each level:**
- Early in investigation (few cases, uncertain geography) → Level 1 (broader)
- As investigation focuses → Level 2 (finer granularity)
- Very localized outbreak → Level 2 + buffer analysis

**Population denominators (international):**
The GADM data does not include population. To compute attack rates internationally:
1. Obtain population data from: national statistical offices, UN OCHA, WorldPop (worldpop.org)
2. Add population column to the output CSV and compute rate manually:
   `attack_rate_per_1k = case_count / population * 1000`
3. Use the WorldPop API for gridded population estimates by country and year

---

## 8. Buffer Analysis

### Concept
Tests whether cases cluster around a hypothesized point source by comparing attack rates
inside vs. outside a fixed radius. Translates a spatial hypothesis into a standard 2×2
table with Risk Ratio (RR) and chi-square test.

### Choosing the right radius
| Source type | Suggested initial radius |
|---|---|
| Restaurant/food facility | 500m (walk-in catchment) |
| Contaminated well/tap water | 200–500m (distribution zone) |
| Environmental toxin (point release) | 500–2,000m (based on dispersion model) |
| Cooling tower / Legionella | 1,000–2,000m |
| Industrial emission | 2,000–10,000m (wind direction matters) |

Run buffer analysis at **a few pre-chosen radii** (e.g., 250m, 500m, 1,000m) and report all of them.
Picking the radius where RR peaks after the fact inflates false positives; if you do, say it was chosen post hoc
(see Multiple comparisons in section 14).

### Interpreting results

| RR | 95% CI | Interpretation |
|---|---|---|
| >2.0, CI excludes 1.0 | Strong | Compelling spatial evidence for point source |
| 1.5–2.0, CI excludes 1.0 | Moderate | Supportive evidence; pursue environmental sampling |
| >1.0, CI includes 1.0 | Suggestive | Not statistically significant; increase N or adjust radius |
| ≈1.0 | Null | No spatial gradient at this radius |
| <1.0 | Protective | Proximity to this source may not explain outbreak |

### Denominator problem
The buffer method requires knowing the **population at risk** — everyone exposed or potentially
exposed in the affected area, not just cases. If the denominator (non-cases inside and outside
buffer) is incomplete, the RR will be biased.

Solutions:
- **Cohort study**: If the exposed population is enumerable (event attendees, employees, school
  children), collect exposure data on all participants, not just cases
- **Case-control**: If denominator is unavailable, select controls from the same community
  and assess their proximity to the source in the standard 2×2 table
- **Flag incomplete denominators**: If only cases are in the line listing, the buffer
  analysis will show 100% attack rate everywhere — a sign the denominator is missing

### Distance distribution output
The console prints a histogram of how cases are distributed by distance from the source.
A dose-response pattern (more cases at shorter distances) is strong epidemiologic evidence
for a point source even when the formal RR is borderline.

---

## 9. Spatial Cluster Detection (LISA)

### Concept
Local Indicators of Spatial Association (LISA) — a local form of Moran's I — identifies
geographic cells where case counts are significantly higher or lower than their neighbors.
This is the analytical equivalent of "circling" hot spots on a spot map, but with statistical
rigor and p-values.

### How the grid works
1. Cases are overlaid on a regular grid of square cells
2. Cases per cell are counted
3. A **spatial weights matrix** is built (Queen contiguity: cells share an edge or corner)
4. Moran's I measures whether high-count cells neighbor other high-count cells

### Grid size selection
| Outbreak type | Suggested grid size |
|---|---|
| Building / institutional | 50–100m |
| Neighborhood / food service area | 200–500m |
| City-wide | 500–1,000m |
| County / regional | 2,000–5,000m |
| National / international | 10,000–50,000m |

**Rule of thumb**: grid size ≈ 2–3× the expected cluster radius. Too small → few cases per
cell, unstable statistics. Too large → clusters masked by cell averaging.

Minimum: at least 5 occupied cells (the script enforces this with a helpful error).

### LISA quadrant types

| Quadrant | Meaning | Color |
|---|---|---|
| HH (Hot Spot) | High-count cell surrounded by high-count neighbors | Red |
| LL (Cold Spot) | Low-count cell surrounded by low-count neighbors | Blue |
| HL (Outlier) | High-count cell surrounded by low-count neighbors | Green |
| LH (Outlier) | Low-count cell surrounded by high-count neighbors | Orange |

Only cells with **p < 0.05** (999 permutations) are colored; others shown in gray.

**Limits of this implementation** (read from `run_cluster`): it analyses case *counts*, not rates, so a
dense area can look like a hot spot without higher risk; and only cells containing at least one case enter the
analysis, so "cold spot" cells are just low-count occupied cells. Treat it as a screening view of the spot map
and confirm with attack rates by area (section 7).

### Global Moran's I: the overall test
- **I > 0, p < 0.05**: positive spatial autocorrelation — cases cluster geographically
- **I ≈ 0, p ≥ 0.05**: random spatial distribution — no evidence of clustering
- **I < 0, p < 0.05**: negative autocorrelation (dispersed/checkerboard pattern) — rare

A non-significant global Moran's I does **not** rule out local clusters — LISA can still
identify significant HH cells even when the global test is non-significant.

### Actionable use cases
- **HH cluster near a water source** → supports contaminated water hypothesis (Step 7)
- **HH cluster in one building / floor** → institutional outbreak investigation
- **Multiple HH clusters in distinct areas** → multi-vehicle or multi-source outbreak
- **No significant clustering (random)** → consider person-to-person transmission or
  widespread common exposure (e.g., broadcast media contamination)

---

## 10. Space-Time Cluster Detection (Knox Test)

### Concept
The Knox test asks: are case pairs that are **geographically close** also **close in time**
more often than chance? A positive result indicates space-time interaction — the signature
of either:
1. **Person-to-person (propagated) transmission**: cases beget cases locally
2. **Time-limited common source**: a brief exposure event at a specific location

### The test mechanics
For all N(N–1)/2 unique case pairs, count those within BOTH:
- **Spatial threshold** (e.g., 500m): cases are geographic neighbors
- **Temporal threshold** (e.g., 3 days): cases have similar onset times

The observed count is compared to 999 permutation distributions (onset dates randomly
shuffled while locations fixed) to get a p-value.

### Threshold selection guidelines

**Spatial threshold:**
| Transmission mode | Suggested spatial threshold |
|---|---|
| Direct contact / respiratory | 10–50m (household/room level) |
| Foodborne (shared meal site) | 100–500m |
| Waterborne (distribution zone) | 200–1,000m |
| Vectorborne (mosquito range) | 200–500m |
| Unknown | Start at 500m; run sensitivity analysis |

**Temporal threshold:**
| Suspected pathogen | Suggested temporal threshold |
|---|---|
| Influenza (IP 1–4d) | 2–4 days |
| Norovirus (IP 12–48h) | 1–2 days |
| Salmonella (IP 6h–6d) | 3–7 days |
| Cholera (IP 2h–5d) | 2–5 days |
| COVID-19 (IP 2–14d) | 5–10 days |
| Unknown | Start at 3 days; run sensitivity analysis |

**Always run the sensitivity table** (printed automatically): if the result is only
significant for one specific threshold combination, the finding is less robust.

### Knox ratio interpretation

| Knox ratio | p-value | Interpretation |
|---|---|---|
| >1.5, p <0.05 | Strong evidence | Clear space-time clustering |
| 1.1–1.5, p <0.05 | Moderate | Some space-time interaction |
| ~1.0, p ≥0.05 | Null | No space-time clustering |
| <1.0, p <0.05 | Unusual | Cases close in space tend to have disparate onsets |

### Propagated vs. point-source patterns
A propagated epidemic (P2P transmission) produces a **ladder pattern** on a space-time
scatterplot: cases appear in successive waves, each one incubation period later than its
spatial neighbor. A point source produces a **tight cluster** early in the epidemic period.

The Knox test does not distinguish these patterns on its own — combine it with the epidemic
curve shape (from `epi_analysis.py --mode epicurve`) to differentiate:
- Point-source curve (sharp peak, rapid decline) + significant Knox → geographically
  constrained common-source event
- Propagated curve (successive waves) + significant Knox → person-to-person transmission

---

## 11. Integration with the 10-Step Framework

| Step | GIS Analysis | Mode | When |
|---|---|---|---|
| **Step 3** Confirm outbreak | Geocode cases; generate spot map | `geocode` → `spotmap` | After line listing started |
| **Step 4** Identify cases | Update spot map with new cases | `spotmap` | After each case-finding expansion |
| **Step 5** Time, Place, Person | Spot map; admin choropleth | `spotmap` → `tract_join` or `admin_join` | Core descriptive step |
| **Step 6** Control measures | Map coverage of interventions | `spotmap` (mark control sites) | During control deployment |
| **Step 7** Develop hypotheses | Buffer around suspect source; clustering | `buffer` → `cluster` | Hypothesis generation |
| **Step 8** Systematic studies | Knox test; refined buffer analysis | `spacetime` → `buffer` | Hypothesis testing |
| **Step 9** Evaluate control | Track incident cases on updated spot map | `spotmap` | Ongoing surveillance |
| **Step 10** Communicate | Export maps for report | All HTML outputs | Report preparation |

### Step 5 — Place: core deliverables
The spot map and choropleth replace the "spot map" described in the CDC Field Epi Manual.
The HTML outputs are suitable for:
- Printing (use browser Print → Save as PDF for publication-quality output)
- Including in MMWR-format reports as "Figure X: Geographic distribution of cases"
- Briefing materials (paste screenshot into PowerPoint)
- Sharing with the response team via encrypted USB drive or approved secure channel (see Data handling; point maps show home locations)

---

## 12. Offline & Resource-Limited Field Use

### Field data collection strategy
When internet access is unavailable or unreliable, collect GPS coordinates at the point
of interview using:
- **KoBoToolbox** (offline-capable ODK form builder, preferred for field epi)
- **ODK Collect** (Android; syncs when internet available)
- **Survey123** (Esri; requires license but works offline)
- **Paper forms + handheld GPS** (last resort; transcribe manually)

All tools export CSV with Latitude and Longitude columns; use `--lat-col / --lon-col`
to bypass geocoding entirely.

### Caching strategy before field deployment
Run these commands before traveling to cache all needed data:
```bash
CACHE=$HOME/.cache/field_epi_gis_cache   # not /tmp: macOS and Linux clear /tmp
mkdir -p "$CACHE"

# For US investigation: cache target state FIPS (e.g., 24=Maryland)
python3 geo_analysis.py --mode tract_join --input dummy.csv --state-fips 24 ...

# For international: cache GADM boundaries for target country
python3 geo_analysis.py --mode admin_join --input dummy.csv \
    --country-code NGA --admin-level 2 ...
```

### What works offline (no internet required)
- `spotmap` — analysis is local, but the script requests OpenStreetMap basemap tiles, so the HTML map may show markers on a blank background with no internet; for offline basemaps use the GeoJSON in QGIS
- `buffer` — calculations are local; the map has the same basemap limitation as spotmap
- `cluster` — calculations are local; same basemap limitation
- `spacetime` — fully local (no map output)
- `tract_join` — offline if tract shapefile cached (`~/.cache/field_epi_gis_cache/tracts_*.gpkg`)
- `admin_join` — offline if GADM file cached or `--boundary-file` provided

### What requires internet
- `geocode --geocoder census` — requires Census API access
- `geocode --geocoder nominatim` — requires OSM Nominatim access
- `tract_join` — requires Census TIGER download (first time only; cached thereafter)
- `tract_join --denominator-source census` — requires ACS API for population data
- `admin_join` — requires GADM download (first time only; cached thereafter)

### Low-bandwidth settings
If internet is available but slow (satellite, 2G):
1. Use `--boundary-file` with pre-downloaded files to skip dynamic downloads
2. Use Nominatim only for small batches (< 50 addresses)
3. Pre-geocode US addresses before travel using Census Geocoder at home station

---

## 13. Output Files Reference

| Mode | Output files | Description |
|---|---|---|
| `geocode` | `*_geocoded.csv` | Input CSV + Latitude, Longitude columns added |
| `spotmap` | `*_spotmap.html` | Interactive case map |
| `spotmap` | `*_spotmap.geojson` | Case points for QGIS/ArcGIS |
| `tract_join` | `*_tracts.csv` | Tract-level case counts + attack rates |
| `tract_join` | `*_choropleth.html` | Tract choropleth map |
| `admin_join` | `*_choropleth.html` | Admin unit choropleth map |
| `buffer` | `*_buffer.html` | Buffer analysis map |
| `cluster` | `*_lisa.html` | LISA hot-spot map |
| `cluster` | `*_lisa.csv` | Per-cell LISA statistics |
| `spacetime` | `*_knox.json` | Knox test summary results |
| `spacetime` | `*_knox_perm.csv` | Full permutation distribution |

---

## 14. Interpreting Results

### Statistical significance in small outbreaks
Field investigations frequently involve small numbers of cases (N < 30). In this setting:
- **Buffer analysis**: the script prints a Yates chi-square value only (no p-value, no Fisher). When any
  expected cell count is < 5, take the inside/outside counts from its table and run
  `epi_analysis.py --mode twobytwo --a .. --b .. --c .. --d ..`, which switches to Fisher's exact;
  interpret directional trends even without significance
- **LISA**: Requires ≥ 5 occupied grid cells; reduce grid size if needed
- **Knox test**: Permutation-based p-values are valid even for small N; use ≥ 999 permutations

### Multiple comparisons
When testing multiple hypotheses (many food items, many buffer locations, many grid cells),
the probability of a false-positive result increases. Report all results, not just
significant ones, and distinguish pre-specified hypotheses from exploratory findings.

### Spatial confounding
Observed geographic clustering may reflect:
- True spatial risk factor (contaminated source, environmental exposure)
- Population density (more cases in denser areas, even at same per-capita rate)
- Healthcare-seeking behavior (cases concentrated near reporting facilities)
- Surveillance artifact (more active case-finding in some areas)

Always examine **attack rates** (not just case counts) by administrative unit to
distinguish density effects from true elevated risk.

---

## 15. Data Sources

### United States
| Data | Source | URL |
|---|---|---|
| Tract/county/state boundaries | Census TIGER/Line | census.gov/cgi-bin/geo/shapefiles |
| Population by tract | ACS 5-year (no key) | api.census.gov/data |
| Social Vulnerability Index | CDC/ATSDR | atsdr.cdc.gov/placeandhealth/svi |
| CDC PLACES (chronic disease) | CDC | cdc.gov/places |
| Environmental facility data | EPA ECHO | echo.epa.gov |
| Food facility locations | FDA CFSAN | fda.gov/food |
| Water system boundaries | EPA SDWIS | epa.gov/ground-water-and-drinking-water |

### International
| Data | Source | URL |
|---|---|---|
| Admin boundaries (all countries) | GADM | gadm.org |
| Gridded population | WorldPop | worldpop.org |
| Admin boundaries + population | UN OCHA HDX | data.humdata.org |
| OpenStreetMap features | Overpass API | overpass-api.de |
| Elevation, hydrology | SRTM / USGS | earthexplorer.usgs.gov |
| Disease surveillance data | WHO AFRO/EMRO | who.int |
| Refugee / displacement data | UNHCR | data.unhcr.org |

### Weather & environmental
| Data | Source | URL |
|---|---|---|
| Historical weather | NOAA NCEI | ncei.noaa.gov |
| Air quality (US) | EPA AQS | aqs.epa.gov |
| Satellite imagery | NASA Worldview | worldview.earthdata.nasa.gov |
| Land cover | USGS NLCD (US) / ESA (global) | mrlc.gov / esa-landcover-cci.org |
