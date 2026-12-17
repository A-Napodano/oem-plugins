#!/usr/bin/env python3
"""
fetch_surveillance.py - fetch public, aggregate surveillance numbers from open APIs (standard library only).

It needs internet access and sends only the public query terms you give it (a condition name, a reporting
area, a region). It never sends case or contact data. If the network or a dataset is unavailable it says so;
do not replace missing numbers with remembered ones.

Modes:
  datasets  Search CDC's open data catalog (data.cdc.gov) by name; shows id, title, last update
  nndss     Weekly notifiable-disease counts for one condition and reporting area (CDC "NNDSS Weekly Data")
  fluview   Weekly influenza-like illness (CDC FluView ILINet) through Carnegie Mellon's Delphi Epidata V5 API
  delphi    Any weekly signal in that API: ED visits for flu, COVID-19 or RSV (nssp), wastewater (nwss), hospital admissions (nhsn)
  updated   When a CDC open-data dataset was last updated
  beam      CDC BEAM Dashboard (SEDRIC) lab isolate data for Salmonella, STEC, Campylobacter, Shigella, Vibrio:
            --view trend      monthly isolates vs the past-two-years average, national or one HHS region
            --view state      monthly isolates, outbreak-associated isolates and new outbreaks for one state
            --view serotypes  most common serotypes/species in a month and their change vs the 2-year average
            --view concern    serotypes of concern: burden and trajectory by food category (periodic, not monthly)
  nors      CDC National Outbreak Reporting System public data: past outbreaks by etiology, mode, setting,
            food or water exposure and state; totals plus the most common vehicles and settings (Step 7 leads)

Examples (run from the skill folder):
  python3 scripts/fetch_surveillance.py --mode datasets --query "NNDSS weekly"
  python3 scripts/fetch_surveillance.py --mode nndss --condition Pertussis --area Maryland --weeks 8
  python3 scripts/fetch_surveillance.py --mode nndss --condition measles --area "U.S. Residents" --weeks 4
  python3 scripts/fetch_surveillance.py --mode fluview --region nat --weeks 8
  python3 scripts/fetch_surveillance.py --mode delphi --source nssp --signal pct_ed_visits_influenza --geo-type state --geo-value md --weeks 8
  python3 scripts/fetch_surveillance.py --mode updated --dataset x9gk-5huc
  python3 scripts/fetch_surveillance.py --mode beam --view trend --pathogen Salmonella --months 12
  python3 scripts/fetch_surveillance.py --mode beam --view trend --pathogen STEC --area "Region 3" --months 6
  python3 scripts/fetch_surveillance.py --mode beam --view state --pathogen Salmonella --area Maryland --serotype Enteritidis
  python3 scripts/fetch_surveillance.py --mode beam --view serotypes --pathogen Salmonella
  python3 scripts/fetch_surveillance.py --mode beam --view concern --pathogen Salmonella --food Chicken
  python3 scripts/fetch_surveillance.py --mode nors --etiology "Salmonella" --primary-mode Food --since 2014
  python3 scripts/fetch_surveillance.py --mode nors --etiology Cryptosporidium --primary-mode Water --area Maryland

What the numbers are (read before using them): NNDSS counts are provisional, by the week the case was
reported to CDC (not onset), and revised later; "Previous 52 weeks max" is the highest weekly count in
the prior year, a rough ceiling for "usual", not a baseline model. A jurisdiction's own surveillance
is the proper baseline for a local outbreak.

BEAM isolate counts are by the month the isolate was reported to the lab system and keep growing for weeks;
the newest month is always incomplete, so this script labels it and leaves it out of "above/below average"
statements. BEAM has no fungal data; for Candida auris or coccidioidomycosis use --mode nndss.
NORS public data are finalized outbreaks only, a year or more behind; they show what has caused outbreaks
of an agent before, not what is happening now.
"""
import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

NNDSS_ID = "x9gk-5huc"
SODA = "https://data.cdc.gov/resource/{id}.json"
VIEWS = "https://data.cdc.gov/api/views/{id}.json"
CATALOG = "https://api.us.socrata.com/api/catalog/v1"
DELPHI = "https://api.delphi.cmu.edu/epidata/fluview/"
UA = "field-epi-skill-fetch/1.0 (public aggregate data only)"


class FetchError(Exception):
    pass


def get_json(url, params=None):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise FetchError(f"the server answered HTTP {e.code} for {url.split('?')[0]}")
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise FetchError(f"could not reach {url.split('?')[0]} ({e}). No live data was retrieved; do not substitute remembered numbers")
    except ValueError:
        raise FetchError(f"{url.split('?')[0]} did not return JSON")


def stamp():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def sq(s):
    """Quote a value for a SoQL string literal."""
    return "'" + s.replace("'", "''") + "'"


def dataset_updated(ds):
    meta = get_json(VIEWS.format(id=ds))
    ts = meta.get("rowsUpdatedAt") or meta.get("viewLastModified")
    when = datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d") if ts else "unknown"
    return meta.get("name", ds), when, meta.get("attribution", "")


def run_datasets(a):
    if not a.query:
        sys.exit("ERROR: --query is required for datasets")
    d = get_json(CATALOG, {"domains": "data.cdc.gov", "q": a.query, "limit": a.limit})
    rows = d.get("results", [])
    print(f"\nCDC open data search for '{a.query}' (retrieved {stamp()})\n")
    if not rows:
        print("No datasets found. Try other words.\n")
        return
    print(f"{'ID':<12}{'Last updated':<14}Title")
    for r in rows:
        res = r["resource"]
        print(f"{res['id']:<12}{(res.get('updatedAt') or '')[:10]:<14}{res['name'][:90]}")
    print("\nOpen a dataset at https://data.cdc.gov/d/<ID>. Read its notes before using the numbers.\n")


def run_updated(a):
    if not a.dataset:
        sys.exit("ERROR: --dataset is required for updated")
    name, when, who = dataset_updated(a.dataset)
    print(f"\n{name} ({a.dataset}): rows last updated {when}. Source: {who or 'not stated'}. Retrieved {stamp()}.\n")


def fnum(v):
    if v in (None, ""):
        return None
    try:
        f = float(v)
        return int(f) if f == int(f) else f
    except ValueError:
        return v


def run_nndss(a):
    if not a.condition or not a.area:
        sys.exit("ERROR: --condition and --area are required for nndss")
    cond = a.condition.strip()
    # reporting-area spelling changed between years ("US RESIDENTS" / "U.S. Residents"): match with dots removed
    where_area = f"upper(replace(states, '.', '')) = {sq(a.area.strip().upper().replace('.', ''))}"
    labels = get_json(SODA.format(id=NNDSS_ID), {"$select": "label", "$where": f"upper(label) like {sq('%' + cond.upper() + '%')}", "$group": "label", "$limit": 50})
    names = sorted(x["label"] for x in labels)
    if not names:
        sys.exit(f"ERROR: no NNDSS label contains '{cond}'. Search the labels with --mode datasets or try another spelling (CDC labels such as 'Measles, Indigenous', 'Pertussis').")
    exact = [n for n in names if n.upper() == cond.upper()]
    use = exact or names
    if len(use) > 3:
        sys.exit("ERROR: '%s' matches many labels; be more specific. Matches: %s" % (cond, "; ".join(use[:12])))
    name, when, who = dataset_updated(NNDSS_ID)
    print(f"\nNNDSS weekly data, {a.area}, retrieved {stamp()}")
    print(f"Dataset: {name} ({NNDSS_ID}), rows last updated {when}. Source: {who}.")
    print("Provisional counts by week reported to CDC (not onset date); revised later. 'Prev 52 wk max' = highest weekly count in the previous 52 weeks.\n")
    for lab in use:
        rows = get_json(SODA.format(id=NNDSS_ID), {
            "$where": f"label = {sq(lab)} AND {where_area}",
            "$order": "year DESC, week DESC", "$limit": a.weeks})
        print(lab)
        if not rows:
            print(f"  no rows for area '{a.area}'. Area names look like 'MARYLAND', 'NEW ENGLAND' or 'US RESIDENTS' (spelling and case vary by year).\n")
            continue
        print(f"  {'Year':<6}{'Week':<6}{'This week':<12}{'Prev 52 wk max':<16}{'YTD':<8}{'Prev-year YTD':<15}Flags")
        for r in rows:
            flags = ",".join(f"{k.split('_')[0]}={r[k]}" for k in ("m1_flag", "m2_flag", "m3_flag", "m4_flag") if r.get(k))
            cells = [fnum(r.get(k)) for k in ("m1", "m2", "m3", "m4")]
            cells = ["-" if c is None else c for c in cells]
            print(f"  {r['year']:<6}{r['week']:<6}{str(cells[0]):<12}{str(cells[1]):<16}{str(cells[2]):<8}{str(cells[3]):<15}{flags}")
        print("  A blank or '-' this-week value with flag '-' means no reported cases that week; 'U' means unavailable, 'N' not reportable (see the dataset notes).\n")
    print("Use as a rough national or state reference only. A local outbreak needs the jurisdiction's own surveillance counts as the baseline.\n")


DELPHI5 = "https://delphi.cmu.edu/epidata/v5"


def get_text(url, params=None):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:400]
        raise FetchError(f"the server answered HTTP {e.code} for {url.split('?')[0]}: {body}")
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise FetchError(f"could not reach {url.split('?')[0]} ({e}). No live data was retrieved; do not substitute remembered numbers")


def run_delphi(a):
    """Weekly signals from the Delphi Epidata V5 API (Carnegie Mellon): flu, COVID-19, RSV, wastewater, hospitalizations."""
    import csv
    import io
    src, sig = a.source, a.signal
    geo_type, geo_value = a.geo_type, (a.geo_value or "").lower()
    if a.mode == "fluview":
        src = src or "fluview_ilinet"
        geo_type = geo_type or ("nation" if a.region in ("nat", "us", "nation") else "state")
        geo_value = geo_value or ("us" if geo_type == "nation" else a.region.lower())
        sig = sig or ("wili" if geo_type in ("nation", "hhs", "census_division") else "ili")
    if not (src and sig and geo_type):
        sys.exit("ERROR: --source, --signal and --geo-type are required for delphi (see the signal lists at "
                 "https://cmu-delphi.github.io/delphi-epidata/api/v5_signals.html)")
    params = {"source": src, "signal": sig, "geo_type": geo_type, "columns": "reference_time,geo_value,value"}
    extra = a.extra_keys or ("age_group:all" if src == "fluview_ilinet" else None)
    if extra:
        params["extra_keys"] = extra
    try:
        upd = get_json(f"{DELPHI5}/metadata/latest_update/", {"source": src}).get("latest_update", "unknown")
    except FetchError:
        upd = "unknown"
    text = get_text(f"{DELPHI5}/snapshot/", params)
    if text.lstrip().startswith("{"):
        sys.exit(f"ERROR: the API refused the query: {text[:400]}")
    rows = [r for r in csv.DictReader(io.StringIO(text)) if not geo_value or r["geo_value"].lower() == geo_value]
    print(f"\nDelphi Epidata V5: source {src}, signal {sig}, {geo_type} {geo_value or '(all)'} (retrieved {stamp()})")
    print(f"Newest ingestion for this source: {upd}. Data are public-domain US government surveillance data served by Carnegie Mellon University's Delphi group; cite the original agency (CDC) and Delphi.\n")
    if not rows:
        print("No rows. Check the signal name and geography (a header-only answer means the signal or geo type does not exist for this source; "
              "state codes are lower-case two letters, the nation is 'us'). Signal lists: https://cmu-delphi.github.io/delphi-epidata/api/v5_signals.html\n")
        return
    rows.sort(key=lambda r: r["reference_time"])
    keep = rows[-a.weeks:]
    print(f"{'Week (reference date)':<24}{'Place':<8}Value")
    for r in keep:
        v = r["value"]
        try:
            v = f"{float(v):.3f}"
        except ValueError:
            pass
        print(f"{r['reference_time'][:10]:<24}{r['geo_value']:<8}{v}")
    print("\nThe newest weeks are revised as reports arrive. Percent signals are shares of visits (not counts); read the signal's documentation page before comparing places or weeks.\n")


# ---------------------------------------------------------------------------------------------------------
# CDC BEAM Dashboard (Bacteria, Enterics, Ameba, and Mycotics) and NORS, both served on data.cdc.gov
# Datasets are listed under "Download the data" on https://www.cdc.gov/beam/dashboard/index.html
# ---------------------------------------------------------------------------------------------------------
BEAM_REPORT = "jbhn-e8xn"     # by state, source type, source site, pathogen, serotype; isolates, outbreak isolates, outbreaks
BEAM_REGION = "khic-yj26"     # by HHS region and pathogen; isolates and past-two-years average
BEAM_TOP30 = "ch83-ush6"      # top 30 serotypes/species by month; isolates, past-two-years average, % change
BEAM_CONCERN = "8na9-qgz7"    # serotypes of concern: burden and trajectory by IFSAC food category
NORS_ID = "5xkq-dg7x"         # National Outbreak Reporting System public data
BEAM_PATHOGENS = ["Campylobacter", "Salmonella", "Shigella", "STEC", "Vibrio"]
BEAM_URL = "https://www.cdc.gov/beam/dashboard/index.html"

STATES = {
    "ALABAMA": "AL", "ALASKA": "AK", "ARIZONA": "AZ", "ARKANSAS": "AR", "CALIFORNIA": "CA", "COLORADO": "CO",
    "CONNECTICUT": "CT", "DELAWARE": "DE", "DISTRICT OF COLUMBIA": "DC", "FLORIDA": "FL", "GEORGIA": "GA",
    "HAWAII": "HI", "IDAHO": "ID", "ILLINOIS": "IL", "INDIANA": "IN", "IOWA": "IA", "KANSAS": "KS",
    "KENTUCKY": "KY", "LOUISIANA": "LA", "MAINE": "ME", "MARYLAND": "MD", "MASSACHUSETTS": "MA",
    "MICHIGAN": "MI", "MINNESOTA": "MN", "MISSISSIPPI": "MS", "MISSOURI": "MO", "MONTANA": "MT",
    "NEBRASKA": "NE", "NEVADA": "NV", "NEW HAMPSHIRE": "NH", "NEW JERSEY": "NJ", "NEW MEXICO": "NM",
    "NEW YORK": "NY", "NORTH CAROLINA": "NC", "NORTH DAKOTA": "ND", "OHIO": "OH", "OKLAHOMA": "OK",
    "OREGON": "OR", "PENNSYLVANIA": "PA", "RHODE ISLAND": "RI", "SOUTH CAROLINA": "SC", "SOUTH DAKOTA": "SD",
    "TENNESSEE": "TN", "TEXAS": "TX", "UTAH": "UT", "VERMONT": "VT", "VIRGINIA": "VA", "WASHINGTON": "WA",
    "WEST VIRGINIA": "WV", "WISCONSIN": "WI", "WYOMING": "WY", "PUERTO RICO": "PR", "GUAM": "GU",
    "VIRGIN ISLANDS": "VI", "US VIRGIN ISLANDS": "VI",
}
CODE_TO_STATE = {v: k.title() for k, v in STATES.items()}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def soda(ds, params):
    return get_json(SODA.format(id=ds), params)


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def ym_label(y, m):
    return f"{MONTHS[int(m) - 1]} {int(y)}"


def beam_pathogen(p):
    if not p:
        sys.exit("ERROR: --pathogen is required for beam (one of: %s). BEAM's public data have no fungal, viral or "
                 "parasitic series; use --mode nndss for Candida auris, coccidioidomycosis, cryptosporidiosis, "
                 "cyclosporiasis, giardiasis, legionellosis, listeriosis or hepatitis A, and --mode nors for past outbreaks."
                 % ", ".join(BEAM_PATHOGENS))
    aliases = {"ECOLI": "STEC", "E COLI": "STEC", "E. COLI": "STEC", "SHIGA": "STEC", "O157": "STEC",
               "CAMPY": "Campylobacter", "SALMONELLOSIS": "Salmonella", "SHIGELLOSIS": "Shigella",
               "VIBRIOSIS": "Vibrio", "CAMPYLOBACTERIOSIS": "Campylobacter"}
    key = p.strip().upper()
    for name in BEAM_PATHOGENS:
        if key == name.upper():
            return name
    if key in aliases:
        return aliases[key]
    for name in BEAM_PATHOGENS:
        if key.startswith(name.upper()[:5]):
            return name
    sys.exit(f"ERROR: BEAM has no pathogen '{p}'. It covers {', '.join(BEAM_PATHOGENS)} only. "
             "For other enteric, waterborne or fungal conditions use --mode nndss (weekly notifiable counts) "
             "or --mode nors (past outbreaks).")


def state_code(area):
    a = area.strip().upper().replace(".", "")
    if len(a) == 2:
        return a
    if a in STATES:
        return STATES[a]
    sys.exit(f"ERROR: state '{area}' not recognized; give a two-letter code (MD) or full name (Maryland).")


def region_where(area):
    """'3', 'Region 3', 'region 3 - philadelphia' -> SoQL clause on hhs_region (values look like 'Region 3 - Philadelphia')."""
    if not area or area.strip().upper() in ("US", "USA", "NATIONAL", "NATION", "NAT", "US RESIDENTS", "ALL"):
        return None, "United States (all HHS regions)"
    digits = "".join(ch for ch in area if ch.isdigit())
    if not digits or not 1 <= int(digits) <= 10:
        sys.exit(f"ERROR: --area for --view trend is an HHS region number 1-10 (e.g. 'Region 3') or 'US'. "
                 "For one state use --view state. Maryland, Virginia, DC, Pennsylvania, Delaware and West Virginia are Region 3.")
    return f"hhs_region like {sq('Region ' + str(int(digits)) + ' -%')}", f"HHS Region {int(digits)}"


def beam_header(ds):
    name, when, who = dataset_updated(ds)
    print(f"Dataset: {name} ({ds}), rows last updated {when}. Source: {who or 'CDC'}; dashboard {BEAM_URL}")
    return when


def months_window(rows, n):
    keys = sorted({(int(r["year"]), int(r["month"])) for r in rows if r.get("year") and r.get("month")})
    return keys[-n:]


def run_beam_trend(a, pathogen):
    where_reg, place = region_where(a.area)
    where = f"pathogen = {sq(pathogen)}" + (f" AND {where_reg}" if where_reg else "")
    rows = soda(BEAM_REGION, {"$select": "year, month, sum(number_of_isolates) as n, sum(past_two_years_average) as avg",
                              "$where": where, "$group": "year, month", "$order": "year DESC, month DESC",
                              "$limit": a.months})
    print(f"\nBEAM isolates by month: {pathogen}, {place} (retrieved {stamp()})")
    beam_header(BEAM_REGION)
    if not rows:
        print("No rows returned.\n")
        return
    rows = sorted(rows, key=lambda r: (int(r["year"]), int(r["month"])))
    print("Isolates reported to CDC's PulseNet/SEDRIC by month. 'Past 2-yr avg' is the same month's average over the two prior years.\n")
    print(f"  {'Month':<11}{'Isolates':>9}{'Past 2-yr avg':>15}{'Ratio':>8}  Note")
    for i, r in enumerate(rows):
        n, av = num(r.get("n")), num(r.get("avg"))
        ratio = f"{n / av:.2f}" if av else "n/a"
        note = "newest month: still accruing, do not compare" if i == len(rows) - 1 else ""
        if i == len(rows) - 2:
            note = "may still rise"
        print(f"  {ym_label(r['year'], r['month']):<11}{int(n):>9}{av:>15.1f}{ratio:>8}  {note}")
    print("\nRead: a ratio well above 1 for complete months suggests more isolates than the same months in the past two years. "
          "Lab-confirmed isolates are a fraction of all illnesses, and testing practice (culture-independent tests) shifts counts.\n")


def run_beam_state(a, pathogen):
    if not a.area:
        sys.exit("ERROR: --area (a state, e.g. Maryland or MD) is required for --view state")
    st = state_code(a.area)
    src = (a.source_type or "Human").title()
    where = f"pathogen = {sq(pathogen)} AND state = {sq(st)}"
    if src != "All":
        where += f" AND source_type = {sq(src)}"
    if a.serotype:
        where += f" AND upper(serotype_species) = {sq(a.serotype.strip().upper())}"
    rows = soda(BEAM_REPORT, {"$select": "year, month, sum(number_of_isolates) as n, sum(outbreak_associated_isolates) as ob, "
                                         "sum(new_outbreaks) as no",
                              "$where": where, "$group": "year, month", "$order": "year DESC, month DESC", "$limit": a.months})
    label = f"{pathogen}{' ' + a.serotype if a.serotype else ''}, {CODE_TO_STATE.get(st, st)}, source {src}"
    print(f"\nBEAM report data by month: {label} (retrieved {stamp()})")
    beam_header(BEAM_REPORT)
    if not rows:
        hint = ""
        if a.serotype:
            hint = " Check the serotype spelling with --view serotypes (e.g. 'Enteritidis', 'I 4,[5],12:i:-', 'O157')."
        print(f"No rows. The state may have reported no isolates in this period, or a filter does not match.{hint}\n")
        return
    rows = sorted(rows, key=lambda r: (int(r["year"]), int(r["month"])))
    print(f"  {'Month':<11}{'Isolates':>9}{'Outbreak-assoc.':>17}{'New outbreaks*':>16}  Note")
    for i, r in enumerate(rows):
        note = "newest month: still accruing" if i == len(rows) - 1 else ""
        print(f"  {ym_label(r['year'], r['month']):<11}{int(num(r.get('n'))):>9}{int(num(r.get('ob'))):>17}"
              f"{int(num(r.get('no'))):>16}  {note}")
    print("\n* Summed across this state's rows; an outbreak can touch more than one serotype or source row, so read it as 'outbreaks were "
          "recognized', not an exact count. 'Outbreak-associated' means the isolate was linked to a recognized outbreak cluster.")
    print("State numbers are where the isolate was reported; they are not your jurisdiction's case counts. Small monthly numbers "
          "swing widely: compare against the same months in prior years (--months 36) before calling a change.\n")


def run_beam_serotypes(a, pathogen):
    where = f"pathogen = {sq(pathogen)}"
    latest = soda(BEAM_TOP30, {"$select": "max(year * 100 + month) as ym", "$where": where})
    if not latest or not latest[0].get("ym"):
        print("No rows returned.\n")
        return
    ym = int(float(latest[0]["ym"]))
    y, m = (a.year, a.month) if a.year and a.month else divmod(ym, 100)
    if not (a.year and a.month):
        # step back one month: the newest month is incomplete
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    rows = soda(BEAM_TOP30, {"$where": f"{where} AND year = {int(y)} AND month = {int(m)}",
                             "$order": "number_of_isolates DESC", "$limit": a.limit})
    print(f"\nBEAM most common {pathogen} serotypes/species, {ym_label(y, m)} (retrieved {stamp()})")
    beam_header(BEAM_TOP30)
    if not (a.year and a.month):
        print(f"Showing the last complete month; {ym_label(*divmod(ym, 100))} is newer but still accruing (use --year/--month to choose).")
    print(f"\n  {'Serotype/species':<32}{'Isolates':>9}{'Past 2-yr avg':>15}{'Change %':>10}")
    for r in rows:
        print(f"  {r.get('serotype_species', '')[:31]:<32}{int(num(r.get('number_of_isolates'))):>9}"
              f"{num(r.get('past_two_years_average')):>15.1f}{num(r.get('change')):>10.1f}")
    print("\nUse it to place a case's serotype: a common serotype rising nationally points toward a widespread source; a rare one makes "
          "matching to a PulseNet cluster (ask the state lab for the WGS cluster code) more informative.\n")


def run_beam_concern(a, pathogen):
    where = f"pathogen = {sq(pathogen)}"
    if a.serotype:
        where += f" AND upper(serotype) = {sq(a.serotype.strip().upper())}"
    if a.food:
        where += f" AND upper(ifsaclevel4) like {sq('%' + a.food.strip().upper() + '%')}"
    rows = soda(BEAM_CONCERN, {"$where": where, "$order": "master_so ASC, n_ill DESC", "$limit": 200})
    print(f"\nBEAM serotypes of concern: burden and trajectory, {pathogen} (retrieved {stamp()})")
    beam_header(BEAM_CONCERN)
    if not rows:
        print("No rows. Food categories use IFSAC names (Beef, Chicken, Pork, Turkey, Fruits, Seeded vegetables, ...); "
              "serotypes are named without 'Salmonella'.\n")
        return
    latest = {}
    for r in rows:  # keep the most recent year_range per food x serotype
        k = (r.get("ifsaclevel4"), r.get("serotype"))
        if k not in latest or r.get("year_range", "") > latest[k].get("year_range", ""):
            latest[k] = r
    print(f"\n  {'Food (IFSAC)':<22}{'Serotype':<22}{'Burden':<10}{'Trajectory':<12}{'Illnesses':>10}{'Hosp.':>7}  Period")
    for r in sorted(latest.values(), key=lambda r: (num(r.get("master_so")) or 99, -num(r.get("n_ill"))))[:a.limit]:
        print(f"  {str(r.get('ifsaclevel4'))[:21]:<22}{str(r.get('serotype'))[:21]:<22}{str(r.get('burden')):<10}"
              f"{str(r.get('trajectory')):<12}{int(num(r.get('n_ill'))):>10}{int(num(r.get('n_hospitalizations'))):>7}  {r.get('year_range')}")
    print("\nThese tables are updated occasionally, not monthly; use them for Step 7 hypotheses (which foods a serotype is usually "
          "linked to), not as a current count.\n")


def run_beam(a):
    pathogen = beam_pathogen(a.pathogen)
    view = a.view or "trend"
    {"trend": run_beam_trend, "state": run_beam_state, "serotypes": run_beam_serotypes, "concern": run_beam_concern}[view](a, pathogen)


def run_nors(a):
    clauses = []
    if a.etiology:
        clauses.append(f"upper(etiology) like {sq('%' + a.etiology.strip().upper() + '%')}")
    if a.primary_mode:
        pm = a.primary_mode.strip().lower()
        mode_map = {"food": "Food", "water": "Water", "person": "Person-to-person", "person-to-person": "Person-to-person",
                    "animal": "Animal contact", "environment": "Environmental contamination other than food/water",
                    "unknown": "Indeterminate/unknown"}
        if pm not in mode_map:
            sys.exit("ERROR: --primary-mode is one of food, water, person, animal, environment, unknown")
        clauses.append(f"primary_mode = {sq(mode_map[pm])}")
    if a.area:
        st = a.area.strip().upper().replace(".", "")
        name = CODE_TO_STATE.get(st, st.title()) if len(st) == 2 else st.title()
        clauses.append(f"upper(state) like {sq('%' + name.upper() + '%')}")
    if a.serotype:
        clauses.append(f"upper(serotype_or_genotype) like {sq('%' + a.serotype.strip().upper() + '%')}")
    if a.setting:
        clauses.append(f"upper(setting) like {sq('%' + a.setting.strip().upper() + '%')}")
    if a.food:
        f = sq('%' + a.food.strip().upper() + '%')
        clauses.append(f"(upper(food_vehicle) like {f} OR upper(ifsac_category) like {f} OR upper(food_contaminated_ingredient) like {f})")
    if a.since:
        clauses.append(f"year >= {int(a.since)}")
    if not clauses:
        sys.exit("ERROR: give at least one of --etiology, --primary-mode, --area, --setting, --food, --since for nors")
    where = " AND ".join(clauses)
    tot = soda(NORS_ID, {"$select": "count(*) as outbreaks, sum(illnesses) as ill, sum(hospitalizations) as hosp, "
                                    "sum(deaths) as deaths, min(year) as y0, max(year) as y1", "$where": where})
    print(f"\nNORS public outbreak data (retrieved {stamp()})")
    name, when, who = dataset_updated(NORS_ID)
    print(f"Dataset: {name} ({NORS_ID}), rows last updated {when}. Source: {who or 'CDC'}.")
    print("Filters: " + "; ".join(f"{k}={v}" for k, v in (("etiology", a.etiology), ("mode", a.primary_mode), ("state", a.area),
                                                            ("serotype", a.serotype), ("setting", a.setting), ("food", a.food),
                                                            ("since", a.since)) if v))
    t = tot[0] if tot else {}
    if not t or not int(num(t.get("outbreaks"))):
        print("\nNo outbreaks match. Etiology names are as reported (e.g. 'Norovirus', 'Salmonella enterica', 'Cryptosporidium', "
              "'Legionella', 'Escherichia coli, Shiga toxin-producing'); states are full names.\n")
        return
    print(f"\n  Outbreaks {int(num(t['outbreaks']))}, illnesses {int(num(t.get('ill')))}, hospitalizations {int(num(t.get('hosp')))}, "
          f"deaths {int(num(t.get('deaths')))}; years {t.get('y0')}-{t.get('y1')}")
    pm = (a.primary_mode or "").strip().lower()
    groups = [("etiology", "Etiology"), ("serotype_or_genotype", "Serotype or genotype"), ("primary_mode", "Primary mode"),
              ("setting", "Setting"), ("ifsac_category", "Food category (IFSAC)"), ("food_vehicle", "Food vehicle"),
              ("water_exposure", "Water exposure"), ("water_type", "Water type"), ("animal_type", "Animal type")]
    skip = set()
    if pm:
        skip.add("primary_mode")
    if pm and pm != "food":
        skip |= {"ifsac_category", "food_vehicle"}
    if pm and pm != "water":
        skip |= {"water_exposure", "water_type"}
    if pm and pm != "animal":
        skip.add("animal_type")
    for col, title in groups:
        if col in skip:
            continue
        g = soda(NORS_ID, {"$select": f"{col}, count(*) as n, sum(illnesses) as ill", "$where": f"{where} AND {col} IS NOT NULL",
                           "$group": col, "$order": "n DESC", "$limit": a.limit})
        if not g:
            continue
        print(f"\n  {title} (top {len(g)} by outbreaks)")
        for r in g:
            print(f"    {int(num(r['n'])):>6} outbreaks {int(num(r.get('ill'))):>8} ill   {str(r.get(col))[:80]}")
    print("\nNORS covers outbreaks that health departments finished and reported, and the public file runs a year or more behind; "
          "it cannot show a current outbreak. Multistate outbreaks are filed under state 'Multistate', so a state filter leaves them out. Use it in Step 7 to list vehicles and settings that have caused this agent's outbreaks "
          "before, then test them with your own data. Small counts can identify places: aggregate before sharing outside the team.\n")


def main():
    p = argparse.ArgumentParser(description="Fetch public surveillance data", epilog=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", required=True, choices=["datasets", "nndss", "delphi", "fluview", "updated", "beam", "nors"])
    p.add_argument("--query")
    p.add_argument("--condition")
    p.add_argument("--area", help="nndss: reporting area; beam trend: HHS region (e.g. 'Region 3') or US; beam state and nors: a state")
    p.add_argument("--region", default="nat", help="fluview: nat, or a state code such as md")
    p.add_argument("--source", help="delphi: source id, e.g. nssp, fluview_ilinet, nwss, nhsn")
    p.add_argument("--signal", help="delphi: signal name, e.g. pct_ed_visits_influenza, wili, ili")
    p.add_argument("--geo-type", dest="geo_type", help="delphi: nation, state, hhs, census_division ...")
    p.add_argument("--geo-value", dest="geo_value", help="delphi: 'us' for the nation, or a lower-case state code such as md")
    p.add_argument("--extra-keys", dest="extra_keys", help="delphi: extra filters such as age_group:all")
    p.add_argument("--weeks", type=int, default=8)
    p.add_argument("--view", choices=["trend", "state", "serotypes", "concern"], help="beam: which BEAM table (default trend)")
    p.add_argument("--pathogen", help="beam: Salmonella, STEC, Campylobacter, Shigella or Vibrio")
    p.add_argument("--serotype", help="beam / nors: serotype, species or genotype, e.g. Enteritidis, O157, jejuni, GII.4")
    p.add_argument("--source-type", dest="source_type", help="beam state view: Human (default), Food, Animal, Environment or All")
    p.add_argument("--food", help="beam concern / nors: food category or vehicle text, e.g. Chicken, Leafy greens")
    p.add_argument("--months", type=int, default=12, help="beam: months to show (default 12)")
    p.add_argument("--year", type=int, help="beam serotypes: year")
    p.add_argument("--month", type=int, help="beam serotypes: month 1-12")
    p.add_argument("--etiology", help="nors: text in the etiology, e.g. Salmonella, Norovirus, Legionella, Cryptosporidium")
    p.add_argument("--primary-mode", dest="primary_mode", help="nors: food, water, person, animal, environment, unknown")
    p.add_argument("--setting", help="nors: text in the setting, e.g. Restaurant, School, Camp, Long-term care")
    p.add_argument("--since", type=int, help="nors: first year to include")
    p.add_argument("--dataset")
    p.add_argument("--limit", type=int, default=10)
    a = p.parse_args()
    if a.weeks < 1 or a.weeks > 104:
        sys.exit("ERROR: --weeks must be between 1 and 104")
    if a.months < 1 or a.months > 120:
        sys.exit("ERROR: --months must be between 1 and 120")
    try:
        {"datasets": run_datasets, "nndss": run_nndss, "delphi": run_delphi, "fluview": run_delphi, "updated": run_updated,
         "beam": run_beam, "nors": run_nors}[a.mode](a)
    except FetchError as e:
        sys.exit(f"ERROR: {e}")


if __name__ == "__main__":
    main()
