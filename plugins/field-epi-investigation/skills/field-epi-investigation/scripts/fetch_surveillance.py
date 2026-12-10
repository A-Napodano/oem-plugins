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

Examples (run from the skill folder):
  python3 scripts/fetch_surveillance.py --mode datasets --query "NNDSS weekly"
  python3 scripts/fetch_surveillance.py --mode nndss --condition Pertussis --area Maryland --weeks 8
  python3 scripts/fetch_surveillance.py --mode nndss --condition measles --area "U.S. Residents" --weeks 4
  python3 scripts/fetch_surveillance.py --mode fluview --region nat --weeks 8
  python3 scripts/fetch_surveillance.py --mode delphi --source nssp --signal pct_ed_visits_influenza --geo-type state --geo-value md --weeks 8
  python3 scripts/fetch_surveillance.py --mode updated --dataset x9gk-5huc

What the numbers are (read before using them): NNDSS counts are provisional, by the week the case was
reported to CDC (not onset), and revised later; "Previous 52 weeks max" is the highest weekly count in
the prior year, a rough ceiling for "usual", not a baseline model. A jurisdiction's own surveillance
is the proper baseline for a local outbreak.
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


def main():
    p = argparse.ArgumentParser(description="Fetch public surveillance data", epilog=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", required=True, choices=["datasets", "nndss", "delphi", "fluview", "updated"])
    p.add_argument("--query")
    p.add_argument("--condition")
    p.add_argument("--area")
    p.add_argument("--region", default="nat", help="fluview: nat, or a state code such as md")
    p.add_argument("--source", help="delphi: source id, e.g. nssp, fluview_ilinet, nwss, nhsn")
    p.add_argument("--signal", help="delphi: signal name, e.g. pct_ed_visits_influenza, wili, ili")
    p.add_argument("--geo-type", dest="geo_type", help="delphi: nation, state, hhs, census_division ...")
    p.add_argument("--geo-value", dest="geo_value", help="delphi: 'us' for the nation, or a lower-case state code such as md")
    p.add_argument("--extra-keys", dest="extra_keys", help="delphi: extra filters such as age_group:all")
    p.add_argument("--weeks", type=int, default=8)
    p.add_argument("--dataset")
    p.add_argument("--limit", type=int, default=10)
    a = p.parse_args()
    if a.weeks < 1 or a.weeks > 104:
        sys.exit("ERROR: --weeks must be between 1 and 104")
    try:
        {"datasets": run_datasets, "nndss": run_nndss, "delphi": run_delphi, "fluview": run_delphi, "updated": run_updated}[a.mode](a)
    except FetchError as e:
        sys.exit(f"ERROR: {e}")


if __name__ == "__main__":
    main()
