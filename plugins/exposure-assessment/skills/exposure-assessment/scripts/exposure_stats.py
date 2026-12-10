#!/usr/bin/env python3
"""Exposure assessment arithmetic. Python standard library only.

Subcommands
  stats     lognormal summary of sample results versus an OEL, with AIHA-style category
  twa       time-weighted average from (concentration, minutes) pairs
  mixture   additive-effects index for several agents (sum of C/L)
  adjust    Brief and Scala adjustment of an OEL for an unusual work schedule
  sampsize  how many workers to sample from a group of N (chance of catching a high-exposure worker)
  minvol    minimum air volume so the lab's quantitation limit is small enough relative to the OEL
  sae       sampling and analytical error from analytical and pump coefficients of variation
  convert   convert a result reported as an element to the compound (molecular-weight ratio)

The OEL you pass in must come from the user's own current source (OSHA PEL, NIOSH REL,
ACGIH TLV from their book, ...). This script never supplies a limit.
Screening-level statistics: say so in the report and have a qualified IH review.
"""
import argparse, math, sys
from math import comb
from statistics import NormalDist, mean, stdev

N = NormalDist()


def parse_results(tokens):
    """Tokens like 0.42 or <0.05 (non-detect at that limit). Returns (values, detects, nondetects)."""
    vals, nd = [], 0
    for t in tokens:
        t = t.strip().rstrip(",")
        if not t:
            continue
        if t.startswith("<"):
            lod = float(t[1:])
            nd += 1
            vals.append((lod, True))
        else:
            vals.append((float(t), False))
    return vals, nd


def substitute(vals, gsd_guess):
    # Hornung and Reed (1990): LOD/sqrt(2) if GSD < 3, LOD/2 if more skewed. Screening only.
    div = math.sqrt(2) if gsd_guess < 3 else 2.0
    return [v / div if is_nd else v for v, is_nd in vals], div


def category(x95, oel):
    r = x95 / oel
    if r < 0.01: return 0, "<1% of OEL"
    if r < 0.10: return 1, "<10% of OEL"
    if r < 0.50: return 2, "10-50% of OEL"
    if r <= 1.0: return 3, "50-100% of OEL"
    return 4, ">100% of OEL"


def utl(mu, sd, n, p=0.95, conf=0.95):
    """Upper tolerance limit on the lognormal p-th percentile (Natrella approximation)."""
    zp, zg = N.inv_cdf(p), N.inv_cdf(conf)
    a = 1 - zg ** 2 / (2 * (n - 1))
    b = zp ** 2 - zg ** 2 / n
    disc = zp ** 2 - a * b
    k = (zp + math.sqrt(disc)) / a
    return math.exp(mu + k * sd), k


def cmd_stats(a):
    vals, nd = parse_results(a.results)
    n = len(vals)
    if n < 3:
        sys.exit("Need at least 3 results for any statistics; 6 or more is the usual minimum.")
    if any(v <= 0 for v, _ in vals):
        sys.exit("Results must be positive numbers.")
    if nd == n:
        sys.exit("All results are non-detects: report as 'below the limit of detection' and compare the LOD to the OEL; no statistics.")
    # two passes: guess GSD from detects-only, pick substitution, recompute
    det = [math.log(v) for v, is_nd in vals if not is_nd]
    g0 = math.exp(stdev(det)) if len(det) > 1 else 1.0
    xs, div = substitute(vals, g0)
    ln = [math.log(x) for x in xs]
    mu, sd = mean(ln), stdev(ln)
    gm, gsd = math.exp(mu), math.exp(sd)
    x95 = math.exp(mu + N.inv_cdf(0.95) * sd)
    am_est = math.exp(mu + sd ** 2 / 2)
    exceed = 1 - N.cdf((math.log(a.oel) - mu) / sd) if sd > 0 else (1.0 if gm > a.oel else 0.0)
    u, k = utl(mu, sd, n)
    cat, catdesc = category(x95, a.oel)
    print(f"n = {n}  ({nd} non-detect{'s' if nd != 1 else ''})  units as entered; OEL = {a.oel:g}")
    if nd:
        print(f"Non-detects substituted with LOD/{div:.3g} (screening method; use ROS or MLE for a final report)")
    print(f"Geometric mean (GM)          {gm:.4g}")
    print(f"Geometric std dev (GSD)      {gsd:.3g}")
    print(f"Estimated arithmetic mean    {am_est:.4g}  (lognormal estimate; unstable when n is small)")
    print(f"95th percentile (X0.95)      {x95:.4g}  = {x95 / a.oel * 100:.0f}% of OEL")
    print(f"UTL 95%,95% (X0.95 upper)    {u:.4g}  = {u / a.oel * 100:.0f}% of OEL   (k = {k:.2f})")
    print(f"Estimated exceedance fraction {exceed * 100:.1f}% of shifts above the OEL")
    print(f"AIHA-style category by X0.95  {cat}  ({catdesc})")
    print(f"Highest single result        {max(v for v, _ in vals):.4g}")
    notes = []
    if n < 6: notes.append("n < 6: too few results for a reliable decision; treat as preliminary.")
    if gsd > 3: notes.append("GSD > 3: highly variable. Check that the group is similar (SEG) and that sampling covers the range of days and tasks.")
    if u > a.oel and x95 <= a.oel: notes.append("X0.95 is under the OEL but the 95/95 tolerance limit is over it: the data cannot show compliance with confidence yet. Uncertain, not acceptable.")
    if cat == 4: notes.append("X0.95 exceeds the OEL: treat as unacceptable until controls or more data show otherwise.")
    for t in notes: print("NOTE:", t)
    print("Screening statistics only; assumes lognormal, representative, randomly chosen results. Have a qualified IH review before a decision.")


def cmd_twa(a):
    pairs = []
    for s in a.pair:
        c, m = s.split(":")
        pairs.append((float(c), float(m)))
    total_min = sum(m for _, m in pairs)
    ref = a.hours * 60
    num = sum(c * m for c, m in pairs)
    print(f"Sampled time: {total_min:.0f} min of {ref:.0f} min reference ({a.hours:g} h)")
    if total_min < ref:
        gap = ref - total_min
        print(f"Unsampled {gap:.0f} min. TWA if unsampled time is zero exposure: {num / ref:.4g}")
        print(f"TWA if unsampled time equals the sampled average: {num / total_min:.4g}")
        print("State and justify the assumption used for the unsampled period.")
    else:
        print(f"TWA = {num / ref:.4g}")
    print("Ceiling and STEL results are compared separately and are not averaged here.")


def cmd_mixture(a):
    tot = 0.0
    for s in a.agent:
        c, l = s.split(":")
        r = float(c) / float(l)
        tot += r
        print(f"  C/L = {float(c):g}/{float(l):g} = {r:.3f}")
    print(f"Sum = {tot:.3f}  ->  {'EXCEEDS 1: limit for the mixture exceeded' if tot > 1 else 'at or below 1'}")
    print("Valid when the agents act on the same organ or system (additive). Check each agent's note in the limit source; independent effects are compared separately.")


def cmd_adjust(a):
    d = (8 / a.hours_day) * ((24 - a.hours_day) / 16)
    out = [f"Daily: {a.hours_day:g} h/day  reduction factor {d:.3f}"]
    if a.hours_week:
        w = (40 / a.hours_week) * ((168 - a.hours_week) / 128)
        out.append(f"Weekly: {a.hours_week:g} h/week  reduction factor {w:.3f}")
    print("\n".join(out))
    if a.oel:
        print(f"Adjusted OEL (daily model) = {a.oel * d:.4g}  from {a.oel:g}")
        if a.hours_week:
            print(f"Adjusted OEL (weekly model) = {a.oel * w:.4g}")
    print("Brief and Scala model. Not appropriate for every agent (for example ceiling or fast-acting irritants, or agents with long half-lives need separate handling). Follow the limit source's guidance.")


def cmd_sampsize(a):
    N_ = a.group
    k = max(1, math.ceil(N_ * a.top))
    for n in range(1, N_ + 1):
        p = 1 - comb(N_ - k, n) / comb(N_, n) if N_ - k >= n else 1.0
        if p >= a.confidence:
            print(f"Group of {N_}: sample {n} randomly chosen workers for {a.confidence * 100:.0f}% confidence of including at least one of the highest {a.top * 100:.0f}% ({k} worker{'s' if k != 1 else ''}).")
            return
    print(f"Sample all {N_} workers.")


def cmd_minvol(a):
    # LOQ in ug; E in mg/m3 (numerically equal to ug/L); F = expected fraction of the limit in the work area.
    v = a.loq / (a.oel * a.fraction)
    print(f"Minimum air volume = LOQ / (E x F) = {a.loq:g} / ({a.oel:g} x {a.fraction:g}) = {v:.4g} L")
    print(f"At {a.fraction * 100:g}% of the limit, this volume puts the sample right at the LOQ. Aim for a concentration LOQ about one-tenth of the limit or lower when you can.")
    print("Check the sampler's maximum volume and the method's breakthrough limit; the lab's procedure list gives recommended flow rates and volumes. A volume above the maximum means a more sensitive method or a different approach.")


def cmd_sae(a):
    sae = math.sqrt(a.cv_analytical ** 2 + a.cv_pump ** 2) * 1.645
    print(f"SAE = sqrt(CVa^2 + CVp^2) x 1.645 = {sae:.4f}  ({sae * 100:.1f}%)   [CVa={a.cv_analytical:g}, CVp={a.cv_pump:g}]")
    if a.result is not None and a.oel:
        y = a.result / a.oel
        print(f"Result/limit (Y) = {y:.3f};  Y - SAE = {y - sae:.3f};  Y + SAE = {y + sae:.3f}")
        if y - sae > 1: print("Exceeds the limit with 95% confidence (one-sided) on this convention.")
        elif y + sae <= 1: print("Under the limit with 95% confidence (one-sided) on this convention.")
        else: print("Within the error band around the limit: not conclusive for this single result.")
        print("Convention used in regulatory compliance work; confirm how your program applies SAE. Ask the laboratory for the analytical CV of your method. Use 0.05 for the pump CV if unknown.")


def cmd_convert(a):
    print(f"Result as compound = {a.result:g} x ({a.mw_compound:g} / {a.mw_element:g}) = {a.result * a.mw_compound / a.mw_element:.4g}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("stats"); s.add_argument("--oel", type=float, required=True, help="occupational exposure limit, same units as results")
    s.add_argument("results", nargs="+", help="results; prefix non-detects with <, e.g. <0.05"); s.set_defaults(f=cmd_stats)
    t = sp.add_parser("twa"); t.add_argument("pair", nargs="+", help="conc:minutes, e.g. 0.8:240"); t.add_argument("--hours", type=float, default=8.0); t.set_defaults(f=cmd_twa)
    m = sp.add_parser("mixture"); m.add_argument("agent", nargs="+", help="conc:limit, e.g. 20:100"); m.set_defaults(f=cmd_mixture)
    j = sp.add_parser("adjust"); j.add_argument("--hours-day", type=float, required=True); j.add_argument("--hours-week", type=float); j.add_argument("--oel", type=float); j.set_defaults(f=cmd_adjust)
    v = sp.add_parser("minvol"); v.add_argument("--loq", type=float, required=True, help="analytical LOQ in micrograms"); v.add_argument("--oel", type=float, required=True, help="limit in mg/m3"); v.add_argument("--fraction", type=float, default=0.1, help="expected exposure as a fraction of the limit (default 0.1)"); v.set_defaults(f=cmd_minvol)
    s2 = sp.add_parser("sae"); s2.add_argument("--cv-analytical", type=float, required=True); s2.add_argument("--cv-pump", type=float, default=0.05); s2.add_argument("--result", type=float); s2.add_argument("--oel", type=float); s2.set_defaults(f=cmd_sae)
    c = sp.add_parser("convert"); c.add_argument("result", type=float); c.add_argument("--mw-compound", type=float, required=True); c.add_argument("--mw-element", type=float, required=True); c.set_defaults(f=cmd_convert)
    z = sp.add_parser("sampsize"); z.add_argument("group", type=int); z.add_argument("--top", type=float, default=0.10); z.add_argument("--confidence", type=float, default=0.90); z.set_defaults(f=cmd_sampsize)
    a = p.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
