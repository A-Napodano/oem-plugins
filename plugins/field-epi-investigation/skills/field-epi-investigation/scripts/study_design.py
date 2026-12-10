#!/usr/bin/env python3
"""
study_design.py - plan an analytic study (standard library only).

Modes:
  samplesize   Cases and controls needed (case-control), or exposed and unexposed people (cohort), to detect an
               odds ratio / relative risk, from the usual exposure level or risk in the comparison group.
  power        Power of a study you can already do (given how many cases and controls exist).
  match        Pick matched controls for each case from a pool (exact match on category columns, +/- years on age).
  questionnaire  Draft a case-interview questionnaire (Markdown plus a CSV header) with the exposure window worked
               out from the disease's incubation period and the exposure types you choose.

Examples (run from the skill folder):
  python3 scripts/study_design.py --mode samplesize --design case-control --p0 0.3 --effect 3 --ratio 2
  python3 scripts/study_design.py --mode samplesize --design cohort --p0 0.05 --effect 2.5
  python3 scripts/study_design.py --mode power --design case-control --p0 0.3 --effect 3 --n-cases 25 --ratio 2
  python3 scripts/study_design.py --mode match --input pool.csv --id-col ID --status-col Status --match-exact Sex Unit --age-col Age --age-tol 5 --controls-per-case 2 --seed 1
  python3 scripts/study_design.py --mode questionnaire --disease hepatitis_a --first-onset 2026-05-10 --modules food contact event --out questionnaire.md

Notes: sample sizes use the normal-approximation formula for two proportions (Fleiss) without continuity correction,
the standard planning approximation. Small outbreaks often cannot reach the numbers; the power mode shows what
the available cases can detect. Exposure level in controls (p0) is a guess: try a few values and show the range.
"""
import argparse
import csv
import math
import random
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import NormalDist

ND = NormalDist()
PARAMS = Path(__file__).resolve().parent.parent / "references" / "disease-parameters.csv"


def die(m):
    sys.exit(f"ERROR: {m}")


def p1_from(design, p0, effect):
    if design == "case-control":  # effect = odds ratio
        return effect * p0 / (1 + p0 * (effect - 1))
    p1 = effect * p0  # effect = relative risk
    if p1 >= 1:
        die(f"p0 {p0:g} x relative risk {effect:g} is {p1:.2f}, above 1; use a smaller p0 or effect")
    return p1


def check_common(a):
    if not (0 < a.p0 < 1):
        die("--p0 must be between 0 and 1 (exposure share in controls, or risk in the unexposed)")
    if a.effect is None or a.effect <= 0 or a.effect == 1:
        die("--effect (odds ratio or relative risk) must be above 0 and not 1")
    if not (0 < a.alpha < 1 and 0 < a.power < 1):
        die("--alpha and --power must be between 0 and 1")
    if a.ratio <= 0:
        die("--ratio must be above 0")


def run_samplesize(a):
    check_common(a)
    p0, p1, r = a.p0, p1_from(a.design, a.p0, a.effect), a.ratio
    za, zb = ND.inv_cdf(1 - a.alpha / 2), ND.inv_cdf(a.power)
    pbar = (p1 + r * p0) / (1 + r)
    n1 = (za * math.sqrt((1 + 1 / r) * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p0 * (1 - p0) / r)) ** 2 / (p1 - p0) ** 2
    n1 = math.ceil(n1)
    n2 = math.ceil(r * n1)
    g1, g2 = ("cases", "controls") if a.design == "case-control" else ("exposed", "unexposed")
    print(f"\nSAMPLE SIZE ({a.design}, two-sided alpha {a.alpha:g}, power {a.power:g})")
    print(f"  Comparison group level p0 = {p0:g}; to detect {'OR' if a.design == 'case-control' else 'RR'} = {a.effect:g} (implied level in {g1}: {p1:.3f})")
    print(f"  Needed: {n1} {g1} and {n2} {g2}  ({n1 + n2} in all; {g2} per {g1[:-1] if g1.endswith('s') else g1} = {r:g})")
    print("  Sensitivity (how the answer moves with the guess for p0):")
    for q in (p0 / 2, p0 * 0.75, p0 * 1.5):
        if 0 < q < 1:
            try:
                pq1 = p1_from(a.design, q, a.effect)
            except SystemExit:
                continue
            pb = (pq1 + r * q) / (1 + r)
            nn = math.ceil((za * math.sqrt((1 + 1 / r) * pb * (1 - pb)) + zb * math.sqrt(pq1 * (1 - pq1) + q * (1 - q) / r)) ** 2 / (pq1 - q) ** 2)
            print(f"    p0 = {q:.3f}: {nn} {g1}")
    print("  More than about 4 controls per case adds little. If you cannot reach these numbers, use --mode power to see what you can detect.\n")


def run_power(a):
    check_common(a)
    if not a.n_cases or a.n_cases < 2:
        die("--n-cases (cases, or exposed people for a cohort) is required")
    p0, p1, r = a.p0, p1_from(a.design, a.p0, a.effect), a.ratio
    za = ND.inv_cdf(1 - a.alpha / 2)
    pbar = (p1 + r * p0) / (1 + r)
    z = (abs(p1 - p0) * math.sqrt(a.n_cases) - za * math.sqrt((1 + 1 / r) * pbar * (1 - pbar))) / math.sqrt(p1 * (1 - p1) + p0 * (1 - p0) / r)
    pw = ND.cdf(z)
    print(f"\nPOWER ({a.design}): {a.n_cases} {'cases' if a.design == 'case-control' else 'exposed'}, {math.ceil(r * a.n_cases)} comparison, p0 {p0:g}, true effect {a.effect:g}, alpha {a.alpha:g}")
    print(f"  Power = {pw:.2f}  (the chance of a statistically significant result if the true effect is {a.effect:g})")
    if pw < 0.8:
        print("  Below 0.80: a negative result from this study would not rule an association out. Say so when reporting.")
    print("  This assumes the exposure level and effect you gave; it is a planning guide, not a guarantee.\n")


def run_match(a):
    try:
        rows = list(csv.DictReader(open(a.input, newline="", encoding="utf-8-sig")))
    except OSError as e:
        die(f"cannot read {a.input}: {e}")
    for c in [a.id_col, a.status_col] + (a.match_exact or []) + ([a.age_col] if a.age_col else []):
        if c not in rows[0]:
            die(f"column '{c}' not found. Columns: {', '.join(rows[0].keys())}")
    rng = random.Random(a.seed)
    cases = [r for r in rows if (r[a.status_col] or "").strip().lower() in ("case", "c", "1", "confirmed", "probable")]
    pool = [r for r in rows if (r[a.status_col] or "").strip().lower() in ("control", "pool", "candidate", "0", "n")]
    if not cases or not pool:
        die(f"need rows with {a.status_col} = Case and rows with {a.status_col} = Control (or Pool); found {len(cases)} cases, {len(pool)} candidates")
    used, out, short = set(), [], []
    def ok(c, k):
        if any((c[x] or "").strip().lower() != (k[x] or "").strip().lower() for x in (a.match_exact or [])):
            return False
        if a.age_col:
            try:
                return abs(float(c[a.age_col]) - float(k[a.age_col])) <= a.age_tol
            except ValueError:
                return False
        return True
    for i, c in enumerate(cases, 1):
        cand = [k for k in pool if k[a.id_col] not in used and ok(c, k)]
        rng.shuffle(cand)
        chosen = cand[:a.controls_per_case]
        for k in chosen:
            used.add(k[a.id_col])
        out.append({"Match_Set": i, "Role": "case", "ID": c[a.id_col]})
        out += [{"Match_Set": i, "Role": "control", "ID": k[a.id_col]} for k in chosen]
        if len(chosen) < a.controls_per_case:
            short.append((c[a.id_col], len(chosen)))
    print(f"\nMATCHING: {len(cases)} cases, {len(pool)} candidate controls, {a.controls_per_case} per case, seed {a.seed}")
    print(f"  Matched sets: {len(cases) - sum(1 for _, n in short if n == 0)}; cases short of controls: {len(short)}")
    for cid, n in short[:20]:
        print(f"    {cid}: found {n} of {a.controls_per_case}; loosen the match or find more candidates")
    if a.out:
        with open(a.out, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["Match_Set", "Role", "ID"])
            w.writeheader()
            w.writerows(out)
        print(f"  Wrote {a.out}")
    print("  Random choice is repeatable with the same --seed. A matched design needs a matched analysis (conditional logistic regression or\n"
          "  matched-pairs odds ratio), not the unmatched 2x2 table; also, any factor you matched on can no longer be studied as a risk factor.\n")


MODULES = {
    "food": ("Food and drink", [
        "For each day in the window, list meals and where they were eaten (home, dining facility, restaurant, event, field ration).",
        "Did you eat or drink any of these (yes / no / unsure, with date): raw or undercooked meat or eggs; unpasteurized milk or juice; raw produce or salad; shellfish; ice; sprouts; leftovers; food from a vendor or potluck?",
        "Which items were shared with others who became ill? Who prepared the food?",
        "Where was the food bought, stored and kept warm or cold?"]),
    "water": ("Water", [
        "Drinking water source (tap, bottled, well, tank, field source, ice) in the window.",
        "Any swimming, hot tub, splash pad, lake or river contact? Dates and place.",
        "Any loss of pressure, boil-water notice, plumbing work or flooding?"]),
    "contact": ("Contact with ill people", [
        "Close contact with anyone with a similar illness in the window (who by ID, date, setting, how long, how close)?",
        "Shared housing, bunk or room, vehicle, workspace, or bathroom with an ill person?",
        "Contact with anyone with a rash, cough, fever, or diarrhea? Household members who are ill?"]),
    "event": ("Gatherings and places", [
        "Events, meetings, ceremonies, parties, trainings, or religious services attended in the window (place, date, time, who else).",
        "Places spent more than an hour (barracks, worksite, gym, clinic, school, childcare, store). Dates.",
        "Public transport, flights, or ships used (dates, routes)."]),
    "travel": ("Travel", [
        "Travel outside the area in the window (place, dates, purpose); contact with travellers or visitors?",
        "Deployment, exercises, or TDY in the window (location, dates)?"]),
    "animal": ("Animals and vectors", [
        "Contact with animals (pets, livestock, wildlife, bats, rodents, birds, reptiles); bites or scratches (date, place)?",
        "Mosquito, tick, or flea bites; outdoor exposure; rodent droppings or dust exposure?"]),
    "healthcare": ("Healthcare and bloodborne exposure", [
        "Healthcare visits, procedures, injections, dental work, or hospital stays in the window (facility, date)?",
        "Tattoos, piercings, shared needles, sexual contacts (ask neutrally, privately, only what the disease requires)?"]),
}


def load_incubation(key):
    try:
        for r in csv.DictReader(open(PARAMS, newline="", encoding="utf-8")):
            if r["key"] == key:
                lo = float(r["incubation_min_days"]) if r["incubation_min_days"].strip() else None
                hi = float(r["incubation_max_days"]) if r["incubation_max_days"].strip() else None
                return r["disease"], lo, hi
    except OSError:
        pass
    die(f"disease '{key}' not found in {PARAMS.name}; give --incubation-min and --incubation-max instead")


def run_questionnaire(a):
    name, lo, hi = (a.disease, None, None)
    if a.disease:
        name, lo, hi = load_incubation(a.disease)
    lo = a.incubation_min if a.incubation_min is not None else lo
    hi = a.incubation_max if a.incubation_max is not None else hi
    if lo is None or hi is None:
        die("no incubation range: give --disease (with values on file) or --incubation-min and --incubation-max in days")
    if lo > hi:
        die("--incubation-min is above --incubation-max")
    mods = a.modules or ["contact", "event", "food"]
    for m in mods:
        if m not in MODULES:
            die(f"unknown module '{m}'. Choose from: {', '.join(MODULES)}")
    win = ""
    if a.first_onset:
        try:
            d = datetime.strptime(a.first_onset, "%Y-%m-%d").date()
        except ValueError:
            die("--first-onset must be YYYY-MM-DD")
        win = f"{(d - timedelta(days=math.ceil(hi))).isoformat()} to {(d - timedelta(days=math.floor(lo))).isoformat()}"
    L = [f"# Case interview questionnaire: {name or 'unnamed illness'}", "",
         "Draft generated by study_design.py. Review and adapt it to the hypotheses before use; pretest on a few cases. Record answers against the Case ID only.", "",
         "## Exposure window", "",
         f"Incubation period on file: {lo:g} to {hi:g} days. For each case, the exposure window runs from onset minus {hi:g} days to onset minus {lo:g} days."
         + (f" For the first reported onset ({a.first_onset}) that is **{win}**; compute each person's own window from their own onset date." if win else " Enter each person's onset date and calculate their window."),
         "If the incubation range is long, shorten the window with the most plausible part first, but record all of it.", "",
         "## A. Identification (use the Case ID, not the name, on forms that travel)", "",
         "- Case ID; interviewer; date and time of interview; respondent (self / proxy: who)",
         "- Age group, sex, unit or workplace or household, usual residence", "",
         "## B. Illness", "",
         "- Onset date and time of the first symptom; each symptom (yes / no / unsure) with date",
         "- Fever (highest temperature), duration of illness, still ill?",
         "- Medical care: where, when, specimens collected, tests and results, hospitalised (dates), outcome",
         "- Vaccination history for this disease (dates, from records where possible); prior infection", ""]
    for i, m in enumerate(mods):
        title, qs = MODULES[m]
        L += [f"## {chr(67 + i)}. {title}", ""] + [f"- {q}" for q in qs] + [""]
    L += ["## Close", "", "- Anyone else you know who is ill? Anything else you think may matter? Best way to reach you for follow-up?", "",
          "Ask the same questions of controls over the same calendar window (use the case's window or an assigned reference date)."]
    text = "\n".join(L) + "\n"
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
        hdr = ["Case_ID", "Interview_Date", "Age_Group", "Sex", "Onset_Date", "Hospitalised", "Outcome", "Vaccinated", "Exposure_Window_Start", "Exposure_Window_End"]
        csvp = Path(a.out).with_suffix(".header.csv")
        csvp.write_text(",".join(hdr + [f"{m}_exposure" for m in mods]) + "\n", encoding="utf-8")
        print(f"Wrote {a.out} and a data-entry header {csvp}")
    else:
        print(text)


def main():
    p = argparse.ArgumentParser(description="Study design helper", epilog=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", required=True, choices=["samplesize", "power", "match", "questionnaire"])
    p.add_argument("--design", default="case-control", choices=["case-control", "cohort"])
    p.add_argument("--p0", type=float, help="exposure share in controls (case-control) or risk in the unexposed (cohort)")
    p.add_argument("--effect", type=float, help="odds ratio (case-control) or relative risk (cohort) to detect")
    p.add_argument("--ratio", type=float, default=1.0, help="controls per case (case-control) or unexposed per exposed (cohort)")
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.8)
    p.add_argument("--n-cases", type=int)
    p.add_argument("--input")
    p.add_argument("--id-col", default="ID")
    p.add_argument("--status-col", default="Status")
    p.add_argument("--match-exact", nargs="*")
    p.add_argument("--age-col")
    p.add_argument("--age-tol", type=float, default=5)
    p.add_argument("--controls-per-case", type=int, default=2)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--out")
    p.add_argument("--disease")
    p.add_argument("--incubation-min", type=float)
    p.add_argument("--incubation-max", type=float)
    p.add_argument("--first-onset")
    p.add_argument("--modules", nargs="*")
    a = p.parse_args()
    {"samplesize": run_samplesize, "power": run_power, "match": run_match, "questionnaire": run_questionnaire}[a.mode](a)


if __name__ == "__main__":
    main()
