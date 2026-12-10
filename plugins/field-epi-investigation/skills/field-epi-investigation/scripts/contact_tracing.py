#!/usr/bin/env python3
"""
contact_tracing.py - contact tracing date calculator (standard library only).

It does the date arithmetic that is easy to get wrong by hand: the case's infectious period, the
window in which contacts must be identified, each contact's monitoring end date and post-exposure
prophylaxis (PEP) deadlines, and who needs follow-up today. Disease values come from
references/disease-parameters.csv (each row cites its CDC source). The script does not decide who
is a contact or what the right public health action is; a public health professional does.

Modes:
  params    Show the parameters on file for a disease, including what is NOT on file
  windows   Infectious period and contact-identification window for one case
  schedule  Monitoring and PEP schedule for a contact list, as of a date
  sites     Where exposures happened: groups contacts and cases by place and flags shared sites

Examples (run from the skill folder):
  python3 scripts/contact_tracing.py --mode params --disease measles
  python3 scripts/contact_tracing.py --mode windows --disease measles --anchor 2026-05-10
  python3 scripts/contact_tracing.py --mode schedule --cases cases.csv --contacts contacts.csv --as-of 2026-05-14

Input files (CSV with a header row; dates as YYYY-MM-DD or M/D/YYYY):
  cases.csv     Case_ID, Disease (a key from disease-parameters.csv), Anchor_Date
                optional: Infectious_End (overrides the computed end), Duration_Days (syphilis: symptom duration)
  contacts.csv  Contact_ID, Case_ID, Last_Exposure_Date
                optional: First_Exposure_Date (PEP windows that count from first exposure use it), Risk_Tier, Symptoms (Y/N), Last_Followup_Date, PEP_Given (Y/N or a date)
  Place (optional, used by --mode sites): contacts.csv Exposure_Setting (barracks, dining facility, ward, flight line...),
                Latitude, Longitude, Symptom_Onset; cases.csv Site (where the case was while infectious), Latitude, Longitude.
For a disease with no values on file, pass --incubation-max and (optionally) --monitor-days on the command line.
"""
import argparse
import csv
import math
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

PARAMS_DEFAULT = Path(__file__).resolve().parent.parent / "references" / "disease-parameters.csv"


class UserError(Exception):
    """A problem with the user's input. In schedule mode it is reported per row; elsewhere it stops the run."""


def die(msg):
    raise UserError(msg)


def parse_date(s, what="date"):
    s = (s or "").strip()
    if not s:
        return None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%d-%b-%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    die(f"cannot read {what} '{s}'. Use YYYY-MM-DD or M/D/YYYY")


def num(s):
    s = (s or "").strip()
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        die(f"expected a number but found '{s}'")


def load_params(path):
    try:
        with open(path, newline="", encoding="utf-8") as f:
            return {r["key"]: r for r in csv.DictReader(f)}
    except OSError as e:
        die(f"cannot read parameters file {path}: {e}")


def get_disease(params, key):
    if key not in params:
        die(f"disease '{key}' is not in the parameters file. Known keys: {', '.join(sorted(params))}")
    return params[key]


def pep_windows(row):
    out = []
    for item in (row.get("pep_windows") or "").split(";"):
        if ":" in item:
            label, days = item.split(":", 1)
            try:
                out.append((label.strip(), int(days)))
            except ValueError:
                die(f"parameters file: PEP window '{item}' for {row.get('key')} is not label:days")
    return out


def fmt(d):
    return d.strftime("%Y-%m-%d (%a)") if d else "-"


def show_params(row):
    print(f"\n{row['disease']}  [{row['status']}]")
    for label, k in (("Anchor event", "anchor_event"), ("Incubation min (days)", "incubation_min_days"),
                     ("Incubation max (days)", "incubation_max_days"),
                     ("Infectious start (days from anchor)", "infectious_start_offset_days"),
                     ("Infectious end (days from anchor)", "infectious_end_offset_days"),
                     ("Infectious period note", "infectious_period_note"),
                     ("Monitoring days after last exposure", "monitor_days"), ("Monitoring basis", "monitor_basis"),
                     ("PEP windows (days from last exposure unless the PEP note says otherwise)", "pep_windows"), ("PEP note", "pep_note"),
                     ("Military toolkit", "military_toolkit"), ("Sources", "sources")):
        v = (row.get(k) or "").strip()
        print(f"  {label + ':':<38}{v if v else 'NOT ON FILE'}")
    print()


def infectious_period(row, anchor, end_override=None, duration=0):
    """Return (start, end, notes). Missing pieces come back as None with a note."""
    notes = []
    so, eo = num(row.get("infectious_start_offset_days")), num(row.get("infectious_end_offset_days"))
    start = anchor + timedelta(days=int(so) - int(duration)) if so is not None else None
    if so is not None and duration:
        notes.append(f"start moved {int(duration)} days earlier for the symptom duration")
    if end_override:
        end = end_override
    elif eo is not None:
        end = anchor + timedelta(days=int(eo))
    else:
        end = None
        notes.append("end date is not fixed by a day count for this disease; pass Infectious_End / --infectious-end")
    if so is None:
        notes.append("start is not fixed by a day count for this disease; enter it by hand")
    return start, end, notes


def run_windows(args, params):
    row = get_disease(params, args.disease)
    anchor = parse_date(args.anchor, "--anchor")
    check_nonneg(args.duration_days, "--duration-days")
    check_nonneg(args.incubation_max, "--incubation-max")
    if anchor is None:
        die("--anchor is required for windows (the date of the anchor event: " + (row["anchor_event"] or "see params") + ")")
    start, end, notes = infectious_period(row, anchor, parse_date(args.infectious_end), args.duration_days or 0)
    show_params(row) if args.verbose else print(f"\n{row['disease']}  [{row['status']}]   anchor ({row['anchor_event'] or 'event not on file'}) = {fmt(anchor)}")
    if start and end and end < start:
        die(f"the infectious period would end ({fmt(end)}) before it starts ({fmt(start)}); check --infectious-end and --anchor")
    print(f"  Infectious period:  {fmt(start)}  to  {fmt(end)}")
    print("  Identify contacts who were exposed to the case during this period (ask where the case was, with whom, for how long).")
    imin, imax = num(row["incubation_min_days"]), num(row["incubation_max_days"])
    if args.incubation_max is not None:
        imax = args.incubation_max
    if imin is not None and imax is not None and start and end:
        print(f"  A secondary case would be expected to start between {fmt(start + timedelta(days=int(imin)))} and {fmt(end + timedelta(days=int(imax)))}")
    if row["status"] == "not on file":
        print("  NOTE: this disease has no values on file; the dates above need the values you supply.")
    elif row["status"] == "partial":
        print("  NOTE: some values for this disease are not on file (see --mode params); supply what is missing.")
    for n in notes:
        print(f"  Note: {n}")
    print()


def truthy(v):
    return (v or "").strip().lower() in ("y", "yes", "1", "true")


def check_nonneg(v, name):
    if v is not None and v < 0:
        die(f"{name} cannot be negative (got {v:g})")


def run_schedule(args, params):
    for p in (args.cases, args.contacts):
        if not p:
            die("--cases and --contacts are required for schedule")
    check_nonneg(args.monitor_days, "--monitor-days")
    check_nonneg(args.incubation_max, "--incubation-max")
    try:
        cases, dup_cases = {}, []
        for r in csv.DictReader(open(args.cases, newline="", encoding="utf-8-sig")):
            cid = r["Case_ID"].strip()
            if cid in cases:
                dup_cases.append(cid)
            cases[cid] = r
        contacts = list(csv.DictReader(open(args.contacts, newline="", encoding="utf-8-sig")))
    except (OSError, KeyError) as e:
        die(f"cannot read input files: {e}. Check the column names listed in --help")
    as_of = parse_date(args.as_of, "--as-of") or date.today()
    if as_of > date.today():
        print(f"WARNING: --as-of {as_of.isoformat()} is in the future; day counts and 'done' flags are projections.")
    hdr = f"{'Contact':<9}{'Case':<7}{'Last exposure':<15}{'In infectious period?':<23}{'Monitor through':<17}{'Day':<8}Action"
    print(f"\nCONTACT SCHEDULE as of {as_of.isoformat()}\n")
    if dup_cases:
        print(f"WARNING: duplicate Case_ID in the cases file ({', '.join(sorted(set(dup_cases)))}); the LAST row for each was used. Fix the file.")
    print(hdr)
    print("-" * 110)
    counts = {"active": 0, "completed": 0, "needs follow-up": 0, "symptomatic": 0, "problem rows": 0}
    seen_contacts, used = set(), {}
    for c in contacts:
        cid, case_id = (c.get("Contact_ID") or "").strip(), (c.get("Case_ID") or "").strip()
        try:
            if cid and cid in seen_contacts:
                raise UserError("duplicate Contact_ID; row skipped")
            seen_contacts.add(cid)
            case = cases.get(case_id)
            if not case:
                raise UserError("no matching case in the cases file; row skipped")
            key = (case.get("Disease") or "").strip()
            row = get_disease(params, key)
            last = parse_date(c.get("Last_Exposure_Date"), f"Last_Exposure_Date for {cid}")
            if last is None:
                raise UserError("no Last_Exposure_Date; row skipped")
            anchor = parse_date(case.get("Anchor_Date"), f"Anchor_Date for {case_id}")
            if anchor is None:
                raise UserError(f"case {case_id} has no Anchor_Date; row skipped")
            dur = num(case.get("Duration_Days")) or 0
            check_nonneg(dur, f"Duration_Days for {case_id}")
            istart, iend, _ = infectious_period(row, anchor, parse_date(case.get("Infectious_End"), f"Infectious_End for {case_id}"), int(dur))
            first = parse_date(c.get("First_Exposure_Date"), f"First_Exposure_Date for {cid}")
            if first and first > last:
                raise UserError("First_Exposure_Date is after Last_Exposure_Date; row skipped")
            if istart and iend:
                if iend < istart:
                    raise UserError(f"infectious period for case {case_id} ends before it starts; check Infectious_End; row skipped")
                inside = "yes" if (istart <= last and (first or last) <= iend) else "NO - check"
            else:
                inside = "unknown"
            mdays = args.monitor_days if args.monitor_days is not None else num(row.get("monitor_days"))
            if mdays is None and args.incubation_max is not None:
                mdays = args.incubation_max
            check_nonneg(mdays, f"monitoring days for {key}")
            mend = last + timedelta(days=math.ceil(mdays)) if mdays is not None else None
            pep = (c.get("PEP_Given") or "").strip()
            windows, pep_warn = [], ""
            basis_first = (row.get("pep_basis") or "").strip() == "first"
            start = first if (basis_first and first) else last
            for label, days in pep_windows(row):
                close = start + timedelta(days=days)
                if pep and pep.lower() not in ("n", "no", "0", "false"):
                    given = parse_date(pep, f"PEP_Given for {cid}") if pep[:1].isdigit() else None
                    state = "given LATE" if given and given > close else "given"
                else:
                    state = "CLOSED" if as_of > close else "open"
                windows.append(f"{label} {close.isoformat()} {state}")
            if basis_first and not first and windows:
                pep_warn = " WARNING: with repeated exposures the real deadlines may be earlier."
            symptomatic = truthy(c.get("Symptoms"))
            lastf = parse_date(c.get("Last_Followup_Date"), f"Last_Followup_Date for {cid}")
            elapsed = (as_of - last).days
            dtxt = f"{elapsed}/{math.ceil(mdays)}" if mdays is not None else "-"
            if symptomatic:
                day = dtxt
                action = "SYMPTOMATIC: isolate, test and notify the health department"
                if mend is None:
                    action += " (no monitoring length on file)"
                counts["symptomatic"] += 1
                counts["active"] += 1
            elif mend is None:
                day, action = "-", "no monitoring length on file: pass --monitor-days or --incubation-max"
            elif elapsed < 0:
                day, action = "-", "last exposure is after the as-of date: check the dates"
            elif as_of > mend:
                day, action = "done", "monitoring period complete: close out and record"
                counts["completed"] += 1
            else:
                day = dtxt
                stale = lastf is None or (as_of - lastf).days >= args.followup_interval
                action = "FOLLOW-UP DUE today" if stale else "on schedule"
                counts["needs follow-up" if stale else "active"] += 1
                if stale:
                    counts["active"] += 1
            used[key] = row
            print(f"{cid:<9}{case_id:<7}{last.isoformat():<15}{inside:<23}{(mend.isoformat() if mend else '-'):<17}{day:<8}{action}")
            if windows:
                how = ("first exposure" if first else "last exposure, because First_Exposure_Date is missing") if basis_first else "last exposure (see the PEP note: not every window counts from exposure)"
                print(f"{'':<9}PEP deadlines (counted from {how}): " + "; ".join(windows) + pep_warn)
        except UserError as e:
            print(f"{cid:<10}{case_id:<8}{e}")
            counts["problem rows"] += 1
    print(f"\nSummary: {len(contacts)} contacts. Active {counts['active']} (of which {counts['needs follow-up']} due follow-up), "
          f"symptomatic {counts['symptomatic']}, completed {counts['completed']}, rows with problems {counts['problem rows']}.")
    print("Monitoring end = last exposure + monitoring days. 'In inf. period?' compares the exposure with the case's infectious period.")
    print("Day = days since last exposure / monitoring days.\n")
    if used:
        print("Where each monitoring length came from (read before closing anyone out):")
        for key, row in sorted(used.items()):
            basis = (row.get("monitor_basis") or "").strip() or "not on file"
            if args.monitor_days is not None:
                basis = f"overridden by --monitor-days {args.monitor_days:g}"
            print(f"  {row['disease']}: {basis}")
            if (row.get("pep_note") or "").strip():
                print(f"    PEP note: {row['pep_note'].strip()}")
        print()


def norm_site(v):
    return " ".join((v or "").strip().lower().split())


def run_sites(args, params):
    if not args.contacts:
        die("--contacts is required for sites (a --cases file adds the cases' own sites)")
    try:
        contacts = list(csv.DictReader(open(args.contacts, newline="", encoding="utf-8-sig")))
        cases = list(csv.DictReader(open(args.cases, newline="", encoding="utf-8-sig"))) if args.cases else []
    except OSError as e:
        die(f"cannot read input files: {e}")
    if contacts and "Exposure_Setting" not in contacts[0]:
        die("the contacts file has no Exposure_Setting column; add it (barracks, dining facility, ward, flight line...)")
    sites = {}
    label = {}
    for c in contacts:
        k = norm_site(c.get("Exposure_Setting"))
        if not k:
            continue
        label.setdefault(k, c["Exposure_Setting"].strip())
        d = sites.setdefault(k, {"contacts": set(), "cases": set(), "sympt": set(), "case_site": set()})
        d["contacts"].add((c.get("Contact_ID") or "").strip())
        d["cases"].add((c.get("Case_ID") or "").strip())
        if truthy(c.get("Symptoms")):
            d["sympt"].add((c.get("Contact_ID") or "").strip())
    for cs in cases:
        k = norm_site(cs.get("Site"))
        if not k:
            continue
        label.setdefault(k, cs["Site"].strip())
        d = sites.setdefault(k, {"contacts": set(), "cases": set(), "sympt": set(), "case_site": set()})
        d["case_site"].add((cs.get("Case_ID") or "").strip())
    no_site = sum(1 for c in contacts if not norm_site(c.get("Exposure_Setting")))
    print(f"\nEXPOSURE SITES ({len(contacts)} contacts, {len(sites)} sites)\n")
    if not sites:
        print("No sites recorded. Ask each case where they were while infectious and each contact where the exposure happened.\n")
        return
    hdr = f"{'Site':<32}{'Contacts':<10}{'Cases':<7}{'Symptomatic':<13}Flag"
    print(hdr)
    print("-" * 100)
    rows = []
    for k, d in sites.items():
        n, nc, ns = len(d["contacts"]), len(d["cases"] | d["case_site"]), len(d["sympt"])
        flags = []
        if nc >= 2:
            flags.append("SHARED BY SEVERAL CASES: look for a common source or place-based spread")
        if ns >= 2:
            flags.append("SEVERAL SYMPTOMATIC CONTACTS: possible secondary spread here")
        if n >= args.min_site_contacts:
            flags.append(f"{n} contacts: consider a site-wide notice or environmental review")
        rows.append((-(len(flags)), -n, label[k], n, nc, ns, flags))
    for _, _, name, n, nc, ns, flags in sorted(rows):
        print(f"{name[:31]:<32}{n:<10}{nc:<7}{ns:<13}{'; '.join(flags) if flags else '-'}")
    if no_site:
        print(f"\n{no_site} contact(s) have no Exposure_Setting; they are not in the table.")
    print("\nA flag is a prompt to investigate, not a finding: a busy site collects contacts simply because many people use it.")
    print("Compare with how many people use the site (denominator) before calling it a source. For coordinates, use geo_analysis.py.\n")
    if args.export_geo:
        export_geo(args, contacts, cases)


def export_geo(args, contacts, cases):
    out, skipped = [], 0
    for cs in cases:
        la, lo = num(cs.get("Latitude")), num(cs.get("Longitude"))
        if la is None or lo is None:
            skipped += 1
            continue
        out.append([cs.get("Case_ID", ""), la, lo, "confirmed", (cs.get("Anchor_Date") or "")])
    for c in contacts:
        la, lo = num(c.get("Latitude")), num(c.get("Longitude"))
        if la is None or lo is None:
            skipped += 1
            continue
        out.append([c.get("Contact_ID", ""), la, lo, "suspected" if truthy(c.get("Symptoms")) else "not a case", (c.get("Symptom_Onset") or "")])
    with open(args.export_geo, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Case_ID", "Latitude", "Longitude", "Classification", "Onset_Date"])
        w.writerows(out)
    print(f"Wrote {len(out)} rows to {args.export_geo} ({skipped} without coordinates skipped). "
          "Cases are 'confirmed', symptomatic contacts 'suspected', other contacts 'not a case'. "
          "Run geo_analysis.py spotmap or buffer on it; coordinates are patient data, so keep the file off shared drives.\n")


def main():
    p = argparse.ArgumentParser(description="Contact tracing date calculator", epilog=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", required=True, choices=["params", "windows", "schedule", "sites"])
    p.add_argument("--params-file", default=str(PARAMS_DEFAULT))
    p.add_argument("--disease", help="key from disease-parameters.csv (use --mode params --disease list to see them)")
    p.add_argument("--anchor", help="windows: date of the anchor event (rash onset, symptom onset, diagnosis...)")
    p.add_argument("--infectious-end", help="windows: end of infectious period when it isn't a fixed number of days")
    p.add_argument("--duration-days", type=int, help="windows: symptom duration to add to a lookback (syphilis)")
    p.add_argument("--incubation-max", type=float, help="override or supply the maximum incubation period in days")
    p.add_argument("--monitor-days", type=float, help="override or supply the monitoring length in days after last exposure")
    p.add_argument("--cases"), p.add_argument("--contacts")
    p.add_argument("--as-of", help="schedule: date to evaluate (default today)")
    p.add_argument("--followup-interval", type=int, default=1, help="schedule: days between check-ins (default 1)")
    p.add_argument("--min-site-contacts", type=int, default=3, help="sites: flag a site with at least this many contacts (default 3)")
    p.add_argument("--export-geo", help="sites: write a CSV that geo_analysis.py can read (needs Latitude and Longitude columns)")
    p.add_argument("--verbose", action="store_true")
    a = p.parse_args()
    try:
        _run(a)
    except UserError as e:
        sys.exit(f"ERROR: {e}")


def _run(a):
    params = load_params(a.params_file)
    if a.mode == "params":
        if not a.disease or a.disease == "list":
            for k, r in params.items():
                print(f"  {k:<22}{r['disease']:<42}{r['status']}")
            return
        show_params(get_disease(params, a.disease))
    elif a.mode == "windows":
        if not a.disease:
            die("--disease is required for windows")
        run_windows(a, params)
    elif a.mode == "sites":
        run_sites(a, params)
    else:
        run_schedule(a, params)


if __name__ == "__main__":
    main()
