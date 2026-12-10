#!/usr/bin/env python3
"""
epi_analysis.py - field epidemiology analysis helper (standard library only).

No pandas/scipy needed, so it runs on a bare Python 3.8+ install.

Modes:
  twobytwo      2x2 statistics from cell counts you type in
  attack_rate   Cohort: attack rate / RR table for one or more exposure columns of a line listing CSV
  case_control  Case-control: OR table for one or more exposure columns of a line listing CSV
  incubation    Incubation summary from exposure and onset date columns
  epicurve      Epidemic curve table (empty intervals included, with a text bar chart); add --svg FILE for a chart
  summary       Descriptive summary of a line listing CSV

Examples (run from the skill folder):
  python3 scripts/epi_analysis.py --mode twobytwo --a 30 --b 20 --c 5 --d 45 --study cohort
  python3 scripts/epi_analysis.py --mode attack_rate --input linelist.csv --exposure Food_A Food_B
  python3 scripts/epi_analysis.py --mode case_control --input study.csv --exposure Well_Water --case-col Status
  python3 scripts/epi_analysis.py --mode incubation --input linelist.csv --exposure-col Meal_Date --onset-col Onset_Date --time-unit hours
  python3 scripts/epi_analysis.py --mode epicurve --input linelist.csv --onset-col Onset_Date --time-unit day [--exposure-col Meal_Date]
  python3 scripts/epi_analysis.py --mode summary --input linelist.csv

Coding it expects (see references/output-templates.md): exposures 1/Yes/Y/True = exposed,
0/No/N/False = unexposed; anything else (9, blank, "Unknown") is excluded and counted in the output.
Dates: YYYY-MM-DD, YYYY-MM-DD HH:MM, or M/D/YYYY (optionally with H:MM).
"""

import argparse
import csv
import math
import sys
from collections import Counter
from datetime import datetime, timedelta

YES = {"1", "yes", "y", "true", "t"}
NO = {"0", "no", "n", "false", "f"}
DEFAULT_ILL = ["C", "P", "S", "Confirmed", "Probable", "Suspect", "Suspected"]
DEFAULT_CASE_CC = ["Case", "C", "P", "Confirmed", "Probable", "1", "Y", "Yes"]  # case-control: suspected excluded
DEFAULT_CONTROL = ["Control", "0", "N", "No"]
NAN = float("nan")

# ─── statistics ───────────────────────────────────────────────────────────────


def attack_rate(cases, total):
    return cases / total * 100 if total else NAN


def risk_ratio(a, b, c, d):
    """RR with log-method 95% CI. Returns (rr, lo, hi, note). note explains any N/A."""
    if a + b == 0 or c + d == 0:
        return NAN, NAN, NAN, "an exposure group is empty"
    if c == 0:
        return NAN, NAN, NAN, "RR undefined: 0 cases among the unexposed (report both attack rates and the exact p-value)"
    rr = (a / (a + b)) / (c / (c + d))
    if a == 0:
        return rr, NAN, NAN, "CI not computable: 0 cases among the exposed"
    se = math.sqrt(1 / a - 1 / (a + b) + 1 / c - 1 / (c + d))
    return rr, math.exp(math.log(rr) - 1.96 * se), math.exp(math.log(rr) + 1.96 * se), ""


def odds_ratio(a, b, c, d):
    """OR with Woolf 95% CI. Zero cells: OR is undefined, so also return a +0.5 (Haldane-Anscombe) estimate.
    Returns (or, lo, hi, note)."""
    if min(a, b, c, d) == 0:
        if a + b == 0 or c + d == 0 or a + c == 0 or b + d == 0:
            return NAN, NAN, NAN, "an entire row or column is empty"
        a2, b2, c2, d2 = a + .5, b + .5, c + .5, d + .5
        o = a2 * d2 / (b2 * c2)
        se = math.sqrt(1 / a2 + 1 / b2 + 1 / c2 + 1 / d2)
        return (o, math.exp(math.log(o) - 1.96 * se), math.exp(math.log(o) + 1.96 * se),
                "zero cell: crude OR undefined; value shown adds 0.5 to every cell (Haldane-Anscombe), interpret with care")
    o = a * d / (b * c)
    se = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return o, math.exp(math.log(o) - 1.96 * se), math.exp(math.log(o) + 1.96 * se), ""


def chi_square_yates(a, b, c, d):
    n = a + b + c + d
    denom = (a + b) * (c + d) * (a + c) * (b + d)
    if denom == 0:
        return NAN, NAN
    chi2 = n * max(abs(a * d - b * c) - n / 2, 0) ** 2 / denom
    return chi2, math.erfc(math.sqrt(chi2 / 2))  # exact upper tail for 1 df


def fisher_exact(a, b, c, d):
    """Two-sided Fisher exact p (sum of tables no more probable than observed)."""
    n = a + b + c + d
    r1, c1 = a + b, a + c
    if n == 0:
        return NAN

    def prob(x):
        return math.comb(c1, x) * math.comb(n - c1, r1 - x) / math.comb(n, r1)

    p_obs = prob(a)
    lo, hi = max(0, r1 - (n - c1)), min(r1, c1)
    return min(1.0, sum(prob(x) for x in range(lo, hi + 1) if prob(x) <= p_obs * (1 + 1e-9)))


def association_test(a, b, c, d):
    """Pick the test the usual way: Fisher when any EXPECTED count is < 5, else Yates chi-square.
    Returns (test_name, chi2_or_None, p)."""
    n = a + b + c + d
    if n == 0:
        return "n/a", None, NAN
    expected = [(a + b) * (a + c) / n, (a + b) * (b + d) / n, (c + d) * (a + c) / n, (c + d) * (b + d) / n]
    if min(expected) < 5:
        return "Fisher's exact", None, fisher_exact(a, b, c, d)
    chi2, p = chi_square_yates(a, b, c, d)
    return "Chi-square (Yates)", chi2, p


def fmt_p(p):
    if p is None or math.isnan(p):
        return "N/A"
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def fmt_ci(lo, hi):
    return "N/A" if math.isnan(lo) or math.isnan(hi) else f"({lo:.2f}-{hi:.2f})"


def fmt_num(x, nd=2):
    return "N/A" if math.isnan(x) else f"{x:.{nd}f}"


def percentile(sorted_vals, q):
    if not sorted_vals:
        return NAN
    pos = (len(sorted_vals) - 1) * q
    lo, hi = int(math.floor(pos)), int(math.ceil(pos))
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (pos - lo)


# ─── input helpers ────────────────────────────────────────────────────────────


def die(msg):
    sys.exit(f"ERROR: {msg}")


def read_csv(path):
    """Read a delimited text file: comma, semicolon, tab or pipe (guessed from the header line); UTF-8 with or
    without a byte-order mark, else Windows-1252 (what Excel often writes). Header names are trimmed."""
    try:
        raw = open(path, "rb").read()
    except OSError as e:
        die(f"cannot read {path}: {e}")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1252")
    head = text.splitlines()[0] if text.strip() else ""
    delim = max(",;\t|", key=head.count) if head else ","
    rows = [{(k or "").strip(): v for k, v in r.items()} for r in csv.DictReader(text.splitlines(), delimiter=delim)]
    if not rows:
        die(f"{path} has no data rows")
    return rows


def need_col(rows, col):
    if col not in rows[0]:
        die(f"column '{col}' not found. Columns are: {', '.join(rows[0].keys())}")


def parse_dt(s):
    s = (s or "").strip()
    if not s:
        return None
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        pass
    for fmt in ("%m/%d/%Y %H:%M", "%m/%d/%Y", "%m/%d/%y", "%d-%b-%Y", "%d-%b-%Y %H:%M", "%d-%b-%y"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def exposure_state(v):
    v = (v or "").strip().lower()
    return True if v in YES else False if v in NO else None


# ─── modes ────────────────────────────────────────────────────────────────────


def print_twobytwo(a, b, c, d, study):
    n = a + b + c + d
    print("\n" + "=" * 60 + "\n2x2 TABLE ANALYSIS\n" + "=" * 60)
    print(f"\n{'':20s}{'Ill/Case':>12s}{'Not ill/Control':>17s}{'Total':>8s}")
    print(f"{'Exposed':20s}{a:>12d}{b:>17d}{a + b:>8d}")
    print(f"{'Not exposed':20s}{c:>12d}{d:>17d}{c + d:>8d}")
    print(f"{'Total':20s}{a + c:>12d}{b + d:>17d}{n:>8d}\n")
    if study == "cohort":
        ar_e, ar_u = attack_rate(a, a + b), attack_rate(c, c + d)
        rr, lo, hi, note = risk_ratio(a, b, c, d)
        print(f"  Attack rate, exposed:    {fmt_num(ar_e, 1)}%  ({a}/{a + b})")
        print(f"  Attack rate, unexposed:  {fmt_num(ar_u, 1)}%  ({c}/{c + d})")
        print(f"  Risk ratio (RR):         {fmt_num(rr)}  95% CI {fmt_ci(lo, hi)}")
        if not (math.isnan(ar_e) or math.isnan(ar_u)):
            ar_diff = ar_e - ar_u
            print(f"  Attributable risk:       {ar_diff:.1f} percentage points")
            if ar_e > 0:
                print(f"  Attributable risk %:     {ar_diff / ar_e * 100:.1f}%")
    else:
        o, lo, hi, note = odds_ratio(a, b, c, d)
        print(f"  Exposed among cases:     {fmt_num(attack_rate(a, a + c), 1)}%  ({a}/{a + c})")
        print(f"  Exposed among controls:  {fmt_num(attack_rate(b, b + d), 1)}%  ({b}/{b + d})")
        print(f"  Odds ratio (OR):         {fmt_num(o)}  95% CI {fmt_ci(lo, hi)}")
    name, chi2, p = association_test(a, b, c, d)
    print(f"  {name}: " + (f"chi2 = {chi2:.3f}, " if chi2 is not None else "") + f"p = {fmt_p(p)}")
    if note:
        print(f"  NOTE: {note}")
    print()


def _tabulate(rows, exposure_cols, classify, label_a, label_b, study):
    """Shared by attack_rate and case_control. classify(row) -> True / False / None (excluded)."""
    for col in exposure_cols:
        need_col(rows, col)
    hdr = f"{'Exposure':<22}{label_a:>9}{label_b:>9}{'Tot':>6}{'%':>7}  |{label_a:>9}{label_b:>9}{'Tot':>6}{'%':>7}  |{'RR' if study == 'cohort' else 'OR':>7}  {'95% CI':<14}{'Test':<10}{'p':>8}  Excl"
    print(hdr)
    print("-" * len(hdr))
    notes = []
    for col in exposure_cols:
        a = b = c = d = excl = 0
        for r in rows:
            outcome, exp = classify(r), exposure_state(r.get(col))
            if outcome is None or exp is None:
                excl += 1
            elif exp:
                a, b = a + outcome, b + (not outcome)
            else:
                c, d = c + outcome, d + (not outcome)
        if study == "cohort":
            est, lo, hi, note = risk_ratio(a, b, c, d)
            pct_e, pct_u = attack_rate(a, a + b), attack_rate(c, c + d)
        else:
            est, lo, hi, note = odds_ratio(a, b, c, d)
            pct_e, pct_u = attack_rate(a, a + c), attack_rate(b, b + d)  # % of cases / controls exposed
        test, _, p = association_test(a, b, c, d)
        if study == "cohort":
            line = f"{col:<22}{a:>9}{b:>9}{a + b:>6}{fmt_num(pct_e, 1):>7}  |{c:>9}{d:>9}{c + d:>6}{fmt_num(pct_u, 1):>7}  |"
        else:
            line = f"{col:<22}{a:>9}{c:>9}{a + c:>6}{fmt_num(pct_e, 1):>7}  |{b:>9}{d:>9}{b + d:>6}{fmt_num(pct_u, 1):>7}  |"
        print(line + f"{fmt_num(est):>7}  {fmt_ci(lo, hi):<14}{test.split()[0]:<10}{fmt_p(p):>8}  {excl}")
        if note:
            notes.append(f"{col}: {note}")
    for n in notes:
        print(f"  NOTE - {n}")
    print("  Excl = rows left out for this exposure (unknown/blank exposure or unclassifiable outcome).\n")


def run_attack_rate(args):
    rows = read_csv(args.input)
    need_col(rows, args.case_col)
    ill = {v.lower() for v in (args.ill_values or DEFAULT_ILL)}
    n_ill = sum(1 for r in rows if (r.get(args.case_col) or "").strip().lower() in ill)
    if n_ill == 0:
        seen = Counter((r.get(args.case_col) or "").strip() or "(blank)" for r in rows)
        die(f"no row in '{args.case_col}' matches the ill values {sorted(ill)}. Values present: {dict(seen)}. Pass --ill-values.")
    present = sorted({(r.get(args.case_col) or "").strip() for r in rows if (r.get(args.case_col) or "").strip().lower() in ill})
    print(f"\nCOHORT ATTACK RATE TABLE  (outcome column '{args.case_col}'; {n_ill} of {len(rows)} rows counted as ill, values found: {present})")
    print("Everything else in that column, including blank, is counted as well. Left cols: exposed; right cols: unexposed.\n")
    _tabulate(rows, args.exposure, lambda r: (r.get(args.case_col) or "").strip().lower() in ill,
              "Ill", "Well", "cohort")


def run_case_control(args):
    rows = read_csv(args.input)
    need_col(rows, args.case_col)
    ill = {v.lower() for v in (args.ill_values or DEFAULT_CASE_CC)}
    ctl = {v.lower() for v in (args.control_values or DEFAULT_CONTROL)}

    def classify(r):
        v = (r.get(args.case_col) or "").strip().lower()
        return True if v in ill else False if v in ctl else None

    seen = Counter((r.get(args.case_col) or "").strip() or "(blank)" for r in rows)
    n_case = sum(k for v, k in seen.items() if v.lower() in ill)
    n_ctl = sum(k for v, k in seen.items() if v.lower() in ctl)
    if n_case == 0 or n_ctl == 0:
        die(f"found {n_case} case(s) and {n_ctl} control(s) in '{args.case_col}'. Values present: {dict(seen)}. "
            "Pass --ill-values and --control-values to match your coding.")

    print(f"\nCASE-CONTROL TABLE  (column '{args.case_col}'; cases: {sorted(ill)}; controls: {sorted(ctl)})")
    print("Left block: cases (exposed / unexposed). Right block: controls. Rows matching neither list are excluded.\n")
    _tabulate(rows, args.exposure, classify, "Exp", "Unexp", "case-control")


def run_incubation(args):
    rows = read_csv(args.input)
    need_col(rows, args.exposure_col)
    need_col(rows, args.onset_col)
    div = {"hour": 3600, "hours": 3600, "day": 86400, "days": 86400}[args.time_unit]
    vals, missing, neg = [], 0, 0
    for r in rows:
        e, o = parse_dt(r.get(args.exposure_col)), parse_dt(r.get(args.onset_col))
        if e is None or o is None:
            missing += 1
            continue
        dur = (o - e).total_seconds() / div
        if dur < 0:
            neg += 1
            continue
        vals.append(dur)
    vals.sort()
    print("\n" + "=" * 50 + "\nINCUBATION PERIOD SUMMARY\n" + "=" * 50)
    print(f"  Cases with usable exposure and onset: {len(vals)} of {len(rows)}   (unit: {args.time_unit})")
    print(f"  Excluded: {missing} missing/unparseable date(s), {neg} with onset BEFORE exposure (check the data)")
    if vals:
        print(f"  Min {vals[0]:.1f} | 2.5th pct {percentile(vals, .025):.1f} | Median {percentile(vals, .5):.1f} | "
              f"Mean {sum(vals) / len(vals):.1f} | 97.5th pct {percentile(vals, .975):.1f} | Max {vals[-1]:.1f}")
        if len(vals) < 20:
            print("  Caution: fewer than 20 cases - percentiles are rough; report the range and median.")
    print()



SVG_COLORS = {"confirmed": "#1f4e79", "probable": "#2e86c1", "suspect": "#aed6f1", "suspected": "#aed6f1", "case": "#1f4e79", "unknown": "#999999"}
SVG_FALLBACK = ["#c0392b", "#27ae60", "#8e44ad", "#d68910", "#16a085", "#7f8c8d"]


def write_epicurve_svg(path, labels, groups, unit_label, title, marks):
    """Epidemic curve as a standalone SVG: one box per case, stacked by group (standard library only)."""
    n = len(labels)
    names = sorted({g for c in groups.values() for g in c})
    colors, fb = {}, iter(SVG_FALLBACK)
    for g in names:
        colors[g] = SVG_COLORS.get(g) or next(fb, "#555555")
    ymax = max([sum(c.values()) for c in groups.values()] + [1])
    box = max(8, min(26, 640 // max(n, 1)))
    left, top, bottom, right = 60, 50, 90, 170
    cw = n * box
    ch = ymax * box
    W, H = left + cw + right, top + ch + bottom
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif" font-size="11">',
         f'<rect width="{W}" height="{H}" fill="white"/>',
         f'<text x="{left}" y="24" font-size="15" font-weight="bold">{title}</text>',
         f'<text x="{left}" y="40" fill="#555">Cases by onset, one box per case (interval: {unit_label})</text>']
    step_y = 1 if ymax <= 12 else (2 if ymax <= 30 else 5)
    for v in range(0, ymax + 1, step_y):
        y = top + ch - v * box
        o.append(f'<line x1="{left}" y1="{y}" x2="{left + cw}" y2="{y}" stroke="#e5e5e5"/>')
        o.append(f'<text x="{left - 8}" y="{y + 4}" text-anchor="end">{v}</text>')
    o.append(f'<text transform="rotate(-90 16 {top + ch / 2})" x="16" y="{top + ch / 2}" text-anchor="middle">Number of cases</text>')
    for i in range(n):
        x = left + i * box
        yb = top + ch
        c = groups.get(i, {})
        for g in sorted(c, key=lambda k: names.index(k)):
            for _ in range(c[g]):
                yb -= box
                o.append(f'<rect x="{x + 1}" y="{yb}" width="{box - 2}" height="{box - 2}" fill="{colors[g]}"><title>{labels[i]}: {g}</title></rect>')
    every = max(1, round(n / 20))
    for i in range(0, n, every):
        x = left + i * box + box / 2
        o.append(f'<text transform="rotate(-60 {x} {top + ch + 14})" x="{x}" y="{top + ch + 14}" text-anchor="end">{labels[i]}</text>')
    o.append(f'<line x1="{left}" y1="{top + ch}" x2="{left + cw}" y2="{top + ch}" stroke="black"/>')
    for pos, text in marks:
        x = left + pos * box
        if 0 <= pos <= n:
            o.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{top + ch}" stroke="#c0392b" stroke-dasharray="4 3"/>')
            o.append(f'<text x="{x + 3}" y="{top + 11}" fill="#c0392b">{text}</text>')
    lx, ly = left + cw + 16, top
    for g in names:
        o.append(f'<rect x="{lx}" y="{ly}" width="12" height="12" fill="{colors[g]}"/><text x="{lx + 18}" y="{ly + 10}">{g}</text>')
        ly += 18
    o.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(o))


def run_epicurve(args):
    rows = read_csv(args.input)
    need_col(rows, args.onset_col)
    pre = []
    if args.exposure_col:
        need_col(rows, args.exposure_col)
        for r in rows:
            e, o = parse_dt(r.get(args.exposure_col)), parse_dt(r.get(args.onset_col))
            if e and o and o < e:
                pre.append(r)
    dts = [d for d in (parse_dt(r.get(args.onset_col)) for r in rows) if d]
    if not dts:
        die(f"no parseable dates in '{args.onset_col}'")
    if args.interval_hours:
        step, label = timedelta(hours=args.interval_hours), f"{args.interval_hours:g}-hour"
        origin = min(dts).replace(minute=0, second=0, microsecond=0)
    elif args.time_unit == "hour":
        step, label, origin = timedelta(hours=1), "hour", min(dts).replace(minute=0, second=0, microsecond=0)
    elif args.time_unit == "week":
        d0 = min(dts)
        step, label, origin = timedelta(days=7), "week (starting Monday)", (d0 - timedelta(days=d0.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
    else:
        step, label, origin = timedelta(days=1), "day", min(dts).replace(hour=0, minute=0, second=0, microsecond=0)
    counts = Counter(int((d - origin) / step) for d in dts)
    n_bins = max(counts) + 1
    fmt = "%Y-%m-%d %H:%M" if step < timedelta(days=1) else "%Y-%m-%d"
    print("\n" + "=" * 60 + f"\nEPIDEMIC CURVE DATA  (interval: {label}; empty intervals shown)\n" + "=" * 60)
    print(f"  {'Interval start':<18}{'Cases':>6}{'Cumul.':>8}")
    cum, out_rows = 0, []
    for i in range(n_bins):
        n = counts.get(i, 0)
        cum += n
        start = (origin + i * step).strftime(fmt)
        out_rows.append((start, n, cum))
        print(f"  {start:<18}{n:>6}{cum:>8}  {'#' * n}")
    print(f"\n  Total with onset date: {len(dts)} of {len(rows)} rows ({len(rows) - len(dts)} missing/unparseable)")
    if args.exposure_col:
        print(f"  WARNING: {len(pre)} plotted case(s) have onset BEFORE exposure ({args.exposure_col}); they are in the curve above. "
              "Check those dates before reading the curve shape." if pre else
              f"  Check: no plotted case has onset before exposure ({args.exposure_col}).")
    else:
        print("  Tip: add --exposure-col to flag onsets that fall before the exposure time.")
    print()
    if args.svg:
        groups = {}
        for r in rows:
            d = parse_dt(r.get(args.onset_col))
            if not d:
                continue
            g = (r.get(args.stack_col) or "unknown").strip().lower() if args.stack_col else "case"
            groups.setdefault(int((d - origin) / step), Counter())[g] += 1
        marks = []
        for m in args.mark or []:
            md = parse_dt(m.split("=")[0])
            if md:
                marks.append(((md - origin) / step, m.split("=", 1)[1] if "=" in m else m))
        for pos, text in marks:
            if not 0 <= pos <= n_bins:
                print(f"  Note: marker '{text}' falls outside the plotted dates and was not drawn.")
        write_epicurve_svg(args.svg, [(origin + i * step).strftime(fmt) for i in range(n_bins)], groups, label,
                           args.title or "Epidemic curve", marks)
        print(f"  Wrote chart {args.svg} (open it in a browser). One box = one case; boxes are stacked by '{args.stack_col or 'all cases'}'.\n")
    if args.out:
        with open(args.out, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["Interval_Start", "New_Cases", "Cumulative"])
            w.writerows(out_rows)
        print(f"  Wrote {args.out}\n")


def run_summary(args):
    rows = read_csv(args.input)
    n = len(rows)
    print("\n" + "=" * 60 + f"\nLINE LISTING SUMMARY  ({n} records)\n" + "=" * 60)
    print(f"  Columns: {', '.join(rows[0].keys())}")
    if "Age" in rows[0]:
        ages = []
        for r in rows:
            try:
                ages.append(float(r["Age"]))
            except (TypeError, ValueError):
                pass
        if ages:
            ages.sort()
            print(f"\n  Age: n={len(ages)}, median {percentile(ages, .5):.1f}, mean {sum(ages) / len(ages):.1f}, range {ages[0]:.0f}-{ages[-1]:.0f}")
    for col in ("Sex", "Classification", "Case_Status", "Status", "Outcome"):
        if col in rows[0]:
            print(f"\n  {col}:")
            for v, k in Counter((r[col] or "(blank)").strip() for r in rows).most_common():
                print(f"    {v}: {k} ({k / n * 100:.1f}%)")
    print()


# ─── CLI ──────────────────────────────────────────────────────────────────────


def main():
    p = argparse.ArgumentParser(description="Field epidemiology analysis helper (stdlib only)",
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("--mode", required=True,
                   choices=["twobytwo", "attack_rate", "case_control", "incubation", "epicurve", "summary"])
    p.add_argument("--input", help="line listing CSV")
    p.add_argument("--exposure", nargs="+", help="exposure column(s) for attack_rate / case_control")
    p.add_argument("--case-col", default="Classification", help="outcome column (default Classification)")
    p.add_argument("--ill-values", nargs="+", help=f"values that count as ill/case (default {DEFAULT_ILL}; case_control default {DEFAULT_CASE_CC}); "
                   "use 'C P' to exclude suspected cases for an analytic study")
    p.add_argument("--control-values", nargs="+", help=f"values that count as controls (default {DEFAULT_CONTROL})")
    p.add_argument("--exposure-col", help="exposure date column (incubation mode; optional in epicurve to flag onsets before exposure)")
    p.add_argument("--onset-col", default="Onset_Date")
    p.add_argument("--time-unit", default="day", choices=["hour", "hours", "day", "days", "week"])
    p.add_argument("--interval-hours", type=float, help="epicurve: custom interval in hours (overrides --time-unit)")
    p.add_argument("--out", help="epicurve: also write the table to this CSV path")
    p.add_argument("--svg", help="epicurve: also write a chart (SVG, opens in any browser) to this path")
    p.add_argument("--stack-col", help="epicurve chart: column to stack boxes by (e.g. Classification, Unit)")
    p.add_argument("--mark", nargs="*", help="epicurve chart: vertical marker lines as DATE=label (e.g. 2026-05-04=Banquet)")
    p.add_argument("--title", help="epicurve chart: title")
    p.add_argument("--study", default="cohort", choices=["cohort", "case-control"])
    for k, h in (("a", "exposed cases"), ("b", "exposed non-cases/controls"),
                 ("c", "unexposed cases"), ("d", "unexposed non-cases/controls")):
        p.add_argument(f"--{k}", type=int, help=f"2x2 cell {k}: {h}")
    args = p.parse_args()

    if args.mode == "twobytwo":
        if None in (args.a, args.b, args.c, args.d):
            die("--a --b --c --d are all required for twobytwo")
        if min(args.a, args.b, args.c, args.d) < 0:
            die("cell counts cannot be negative")
        print_twobytwo(args.a, args.b, args.c, args.d, args.study)
        return
    if not args.input:
        die(f"--input is required for {args.mode}")
    if args.mode in ("attack_rate", "case_control") and not args.exposure:
        die(f"--exposure is required for {args.mode}")
    if args.mode == "incubation":
        if not args.exposure_col:
            die("--exposure-col is required for incubation")
        if args.time_unit == "week":
            die("incubation supports --time-unit hours or days")
    {"attack_rate": run_attack_rate, "case_control": run_case_control, "incubation": run_incubation,
     "epicurve": run_epicurve, "summary": run_summary}[args.mode](args)


if __name__ == "__main__":
    main()
