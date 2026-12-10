#!/usr/bin/env python3
"""
outbreak_detection.py - is the count "more than expected"? (standard library only)

Epidemiologists compare an observed count with what past data predict. Counts of rare events in a fixed
period are usually modelled as Poisson, so the question becomes: if the true rate were the usual one, how
likely is a count this high? This script does that arithmetic and checks the assumptions that most often
break it. It informs the Step 3 judgment; it does not make the determination (artifacts, case definition
changes and context still matter).

Modes:
  poisson     Exact Poisson test of an observed count against an expected count (or an expected rate x
              population), with the observed/expected ratio and an exact confidence interval. If you give
              baseline counts, it also checks overdispersion and, when the baseline varies more than a
              Poisson allows, also reports a negative binomial p-value.
  limits      Historical-limits comparison in the style CDC uses for notifiable disease tables: current count
              against the mean and 2 standard deviations of comparable past periods.
  ears        Early-warning (EARS C1 / C2) alerts on a daily or weekly series: today's count against the mean
              and standard deviation of a recent baseline window.

Examples (run from the skill folder):
  python3 scripts/outbreak_detection.py --mode poisson --observed 12 --expected 4.2
  python3 scripts/outbreak_detection.py --mode poisson --observed 12 --baseline 3 5 4 6 2 4 --periods-scale 1
  python3 scripts/outbreak_detection.py --mode poisson --observed 9 --population 25000 --baseline-rate 8 --rate-per 100000
  python3 scripts/outbreak_detection.py --mode limits --observed 14 --baseline 3 5 4 6 2 4 7 5 3 4 6 5 4 2 3
  python3 scripts/outbreak_detection.py --mode ears --input daily.csv --value-col Count --date-col Date --method c2
"""
import argparse
import csv
import math
import statistics
import sys


def die(m):
    sys.exit(f"ERROR: {m}")


# ---- Poisson ---------------------------------------------------------------------------------------
def pois_pmf(k, lam):
    return math.exp(-lam + k * math.log(lam) - math.lgamma(k + 1)) if lam > 0 else (1.0 if k == 0 else 0.0)


def pois_cdf(k, lam):  # P(X <= k)
    if k < 0:
        return 0.0
    return min(1.0, sum(pois_pmf(i, lam) for i in range(0, int(k) + 1)))


def pois_sf(k, lam):  # P(X >= k)
    if k <= 0:
        return 1.0
    return max(0.0, 1.0 - pois_cdf(k - 1, lam))


def bisect(f, lo, hi, target, increasing, it=200):
    for _ in range(it):
        mid = (lo + hi) / 2
        if (f(mid) < target) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def exact_ci(k, alpha=0.05):
    """Garwood exact CI for a Poisson mean given observed k."""
    lo = 0.0 if k == 0 else bisect(lambda l: pois_sf(k, l), 1e-9, max(10.0, k * 10 + 10), alpha / 2, True)
    hi = bisect(lambda l: pois_cdf(k, l), 1e-9, max(10.0, k * 10 + 10), alpha / 2, False)
    return lo, hi


# ---- negative binomial (method of moments) -------------------------------------------------------------
def nb_sf(k, mean, var):
    """P(X >= k) for a negative binomial with the given mean and variance (var > mean)."""
    r = mean * mean / (var - mean)
    p = r / (r + mean)
    cdf = 0.0
    for i in range(0, int(k)):
        cdf += math.exp(math.lgamma(i + r) - math.lgamma(r) - math.lgamma(i + 1) + r * math.log(p) + i * math.log(1 - p))
    return max(0.0, 1.0 - cdf)


def run_poisson(a):
    if a.observed is None or a.observed < 0 or a.observed != int(a.observed):
        die("--observed must be a whole number of cases, 0 or more")
    k = int(a.observed)
    base = a.baseline
    mean_b = var_b = None
    if base:
        if len(base) < 2:
            die("give at least 2 baseline values so a mean and variance can be estimated")
        mean_b = statistics.mean(base)
        var_b = statistics.variance(base)
    if a.expected is not None:
        exp = a.expected
        src = f"expected count you gave ({exp:g})"
    elif a.population is not None and a.baseline_rate is not None:
        exp = a.population * a.baseline_rate / a.rate_per
        src = f"baseline rate {a.baseline_rate:g} per {a.rate_per:g} x population {a.population:g} = {exp:.3g}"
    elif mean_b is not None:
        exp = mean_b * a.periods_scale
        src = f"mean of {len(base)} baseline periods ({mean_b:.3g}) x scale {a.periods_scale:g}"
    else:
        die("give --expected, or --population with --baseline-rate, or --baseline counts")
    if exp <= 0:
        die("the expected count must be above 0 (with a baseline mean of 0, any case is unexpected; say so directly)")
    p = pois_sf(k, exp)
    lo, hi = exact_ci(k, a.alpha)
    print("\nPOISSON TEST: is the observed count higher than expected?")
    print(f"  Observed cases:        {k}")
    print(f"  Expected cases:        {exp:.3g}   (from {src})")
    print(f"  Observed / expected:   {k / exp:.2f}   (exact {100 * (1 - a.alpha):.0f}% CI {lo / exp:.2f} to {hi / exp:.2f}, treating the expected count as known)")
    print(f"  P(count >= {k} | expected {exp:.3g}) = {p:.4g}   (one-sided exact Poisson)")
    if mean_b is not None and var_b is not None:
        disp = var_b / mean_b if mean_b > 0 else float("nan")
        print(f"  Baseline: mean {mean_b:.3g}, variance {var_b:.3g}, variance/mean {disp:.2f} (about 1 if Poisson fits)")
        if disp > 1.5:
            print("  WARNING: the baseline varies more than a Poisson allows (seasonality, earlier outbreaks, clustering), so the Poisson p-value is too small.")
            if var_b > mean_b:
                pnb = nb_sf(k, exp, exp * disp) if exp * disp > exp else p
                print(f"  Negative binomial p (same mean, baseline-scaled variance): {pnb:.4g}; trust this one more than the Poisson p.")
        if len(base) < 5:
            print("  CAUTION: fewer than 5 baseline periods; the expected count itself is uncertain, which this p-value ignores.")
        if a.expected is None and a.population is None:
            # simple allowance for uncertainty in the baseline mean
            se = math.sqrt(var_b / len(base)) * a.periods_scale
            print(f"  Expected count uncertainty: standard error of the baseline mean x scale = {se:.2f}; if the true expected count is {exp + 2 * se:.2f}, p = {pois_sf(k, exp + 2 * se):.4g}")
    print("\n  Reading it: a small p means this count would be unusual if the usual rate still applied. It does not say why.")
    print("  Before calling it an outbreak, rule out artifacts (new testing, a changed case definition, reporting catch-up, a population change) and check the count is for the same period length as the baseline.")
    print("  With many diseases, places or weeks examined, some small p-values appear by chance; a p of 0.05 among 20 looks is expected once.\n")


def run_limits(a):
    base = a.baseline
    if a.observed is None or not base or len(base) < 5:
        die("limits needs --observed and at least 5 --baseline counts (CDC uses the same and adjacent 4-week periods from 5 earlier years, 15 values)")
    m, sd = statistics.mean(base), statistics.stdev(base)
    ratio = a.observed / m if m > 0 else float("inf")
    upper = m + 2 * sd
    print("\nHISTORICAL LIMITS")
    print(f"  Observed: {a.observed:g}   Baseline: n={len(base)}, mean {m:.2f}, SD {sd:.2f}")
    print(f"  Ratio observed/mean: {ratio:.2f}   Upper limit (mean + 2 SD): {upper:.2f}")
    if a.observed > upper:
        print("  RESULT: above the historical limit (observed exceeds mean + 2 SD).")
    else:
        print("  RESULT: within the historical limit.")
    print("  This is a screening rule used for national tables. It does not account for trends or seasonality, so compare the same time of year,")
    print("  and a single value just over the limit is expected about 1 time in 40 by chance.\n")


def run_ears(a):
    if not a.input:
        die("ears needs --input (a CSV with a date column and a count column)")
    try:
        rows = list(csv.DictReader(open(a.input, newline="", encoding="utf-8-sig")))
    except OSError as e:
        die(f"cannot read {a.input}: {e}")
    if not rows or a.value_col not in rows[0]:
        die(f"column '{a.value_col}' not found in {a.input}")
    vals, dates = [], []
    for i, r in enumerate(rows, 2):
        try:
            vals.append(float(r[a.value_col]))
        except (TypeError, ValueError):
            die(f"line {i}: '{r[a.value_col]}' in {a.value_col} is not a number")
        dates.append(r.get(a.date_col, str(i - 1)))
    bl, guard = a.baseline_len, (2 if a.method == "c2" else 0)
    need = bl + guard + 1
    if len(vals) < need:
        die(f"need at least {need} rows for method {a.method} with a baseline of {bl}")
    print(f"\nEARS {a.method.upper()} (baseline {bl} periods, {guard} guard periods, alert when z > {a.threshold:g})\n")
    print(f"{'Date':<14}{'Count':<8}{'Baseline mean':<15}{'SD':<8}{'z':<8}Alert")
    n_alert = 0
    for t in range(need - 1, len(vals)):
        window = vals[t - guard - bl: t - guard]
        m, sd = statistics.mean(window), statistics.stdev(window)
        sd_eff = max(sd, 0.5)  # floor: a flat-zero baseline would otherwise give infinite z
        z = (vals[t] - m) / sd_eff
        alert = z > a.threshold
        n_alert += alert
        print(f"{dates[t]:<14}{vals[t]:<8g}{m:<15.2f}{sd:<8.2f}{z:<8.2f}{'ALERT' if alert else ''}")
    print(f"\n{n_alert} alert(s) in {len(vals) - need + 1} evaluated periods. With a threshold of 3, a few false alerts per 1000 periods are expected;")
    print("daily counts with weekday patterns or many zeros need a longer baseline or weekly totals. An alert is a prompt to look, not a determination.\n")


def main():
    p = argparse.ArgumentParser(description="Outbreak detection helper", epilog=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", required=True, choices=["poisson", "limits", "ears"])
    p.add_argument("--observed", type=float)
    p.add_argument("--expected", type=float)
    p.add_argument("--baseline", type=float, nargs="+", help="counts from comparable past periods (same length as the current period)")
    p.add_argument("--periods-scale", type=float, default=1.0, help="multiply the baseline mean by this (e.g. 2 if the current period is twice as long)")
    p.add_argument("--population", type=float)
    p.add_argument("--baseline-rate", type=float)
    p.add_argument("--rate-per", type=float, default=100000)
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--input")
    p.add_argument("--date-col", default="Date")
    p.add_argument("--value-col", default="Count")
    p.add_argument("--method", default="c2", choices=["c1", "c2"])
    p.add_argument("--baseline-len", type=int, default=7)
    p.add_argument("--threshold", type=float, default=3.0)
    a = p.parse_args()
    {"poisson": run_poisson, "limits": run_limits, "ears": run_ears}[a.mode](a)


if __name__ == "__main__":
    main()
