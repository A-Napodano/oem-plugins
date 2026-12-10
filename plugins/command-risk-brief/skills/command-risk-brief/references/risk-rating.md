# Risk rating: likelihood x severity, actual vs perceived

Read this when filling the Assessment. The matrix is the one on the DD 2977 deliberate risk assessment worksheet (copied from a screenshot the user supplied; check it against the current form). It lives in `scripts/build_slide.py`; print it with `python3 scripts/build_slide.py --print-matrix`. Keeping it in one place means the slide, script and memo cannot quote different ratings.

## The matrix

Rows are probability (likelihood), columns are severity. EH = Extremely High, H = High, M = Medium, L = Low.

| Probability | I Catastrophic | II Critical | III Moderate | IV Negligible |
|---|---|---|---|---|
| A Frequent | EH | EH | H | M |
| B Likely | EH | H | M | L |
| C Occasional | H | H | M | L |
| D Seldom | H | M | L | L |
| E Unlikely | M | L | L | L |

Take the rating from the table, never from feel, and never from memory: a plausible-looking but wrong cell (for example Occasional x Critical is High, not Medium) is easy to write from memory and has happened. If you cannot run the script, copy the cell from the table above.

## Choosing the inputs

**Probability** (expected frequency):
- Frequent: continuous, regular, or inevitable occurrences
- Likely: several or numerous occurrences
- Occasional: sporadic or intermittent occurrences
- Seldom: infrequent occurrences
- Unlikely: possible occurrences but improbable

State the period it applies to (the exercise, the deployment, the decision window), given the mitigations actually in place. "Unlikely" over two weeks is not "unlikely" over a year.

**Severity** (expected consequence). The worksheet defines it in terms of people, equipment, and the two things every brief rates, mission and unit readiness:
- Catastrophic: death, unacceptable loss or damage, mission failure, or unit readiness eliminated
- Critical: severe injury, illness, loss, or damage; significantly degraded unit readiness or mission capability
- Moderate: minor injury, illness, loss, or damage; somewhat degraded unit readiness or mission capability
- Negligible: minimal injury, loss, or damage; little or no impact to unit readiness or mission capability

For the **Mission** row use the mission-capability wording; for the **Force readiness** row use the unit-readiness wording. Rate the outcome that is plausible, not the most dramatic one; cover the dramatic one as "worst plausible" under Anticipated developments.

**Unknown input.** If probability or severity cannot be judged, enter `unknown`. The rating becomes "Not yet assessable", and the reason belongs on the Unknown variables list. Do not guess to fill the cell.

**Confidence** is separate from the rating: how sure you are of the two inputs (Low / Medium / High). A Low rating with Low confidence is a different message from a Low rating with High confidence; say which. Note that "Moderate" is a severity name and "Medium" is a risk rating name; keep them distinct in speech and on paper.

## Actual vs perceived

- **Actual**: what the evidence supports (matrix output).
- **Perceived**: how concerned the relevant people are. Name who (command, troops, families, host nation, media) and the basis (what they have seen or heard). Rate Low / Medium / High.
- **Gap**: perceived above actual means rumor, morale and decision pressure are the problem and a communication task follows; perceived below actual means complacency and a reminder task follows. The slide builder prints "above actual" or "below actual" automatically.
- Perceived risk is itself a mission and readiness risk (a worried force or host nation changes behavior). Say so when the gap is large, but do not raise the actual rating because of it.

## Mitigation and residual risk

For each row list mitigations and mark each **in place** or **proposed**, then give the residual rating assuming proposed items are adopted. Show the commander both ("Medium now; Low if recommendations 1 to 4 are adopted"), because the decision is whether to adopt them.

## Using a different matrix

If the unit uses a different matrix, save it as JSON with the same shape as the default and pass `--matrix`:

```json
{
  "severity":   ["Catastrophic", "Critical", "Moderate", "Negligible"],
  "likelihood": ["Frequent", "Likely", "Occasional", "Seldom", "Unlikely"],
  "ratings": [["Extremely High", "Extremely High", "High", "Medium"], ...]
}
```

`ratings` has one row per likelihood (in order) and one column per severity (in order). Rating names must be among Low, Medium, High, Extremely High to get colors. If the unit uses different names, map them to these four in the file and keep the unit's wording in the memo and script.
