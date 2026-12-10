# Worked example (a test scenario, not a real event)

Scenario: a unit commander is briefed before a two-week overseas exercise while a filovirus outbreak is reported in a neighboring country. Only two facts were given (13 confirmed cases, 8 deaths); everything else is marked unknown. This shows the shape and how uncertainty is carried. It is one pattern: a threat with few facts. A brief about a known, bounded event should be shorter on unknowns and longer on options.

## Core (SBAR)

**S: Situation.** BLUF: mission risk is low and force readiness risk is medium, both with low confidence while the location is unknown. Recommend preparing to proceed with enhanced force health protection; decide go/no-go once the three key unknowns are confirmed. Facts: 13 confirmed cases, 8 deaths (as reported by the user, unverified, [source/date]).

**B: Background.** Filovirus; spreads by direct contact with body fluids of the sick or dead, or from bat exposure; not spread by people without symptoms; incubation about 2 to 21 days; no routinely available vaccine or treatment (general knowledge, verify). Exercise: [location, dates, N personnel]; strong trade and travel links to the affected country.

**A: Assessment.**

| Risk | Likelihood x Severity | Actual | Conf. | Perceived | Mitigation (in place / proposed) | Residual |
|---|---|---|---|---|---|---|
| Mission | Seldom x Moderate | Low | Low | Medium (command, host nation); above actual | In place: [host-nation entry screening?] Proposed: contingency dates, travel-limit watch | Low |
| Force readiness | Occasional x Moderate | Medium | Low | High (troops, families); above actual | Proposed: no travel to affected country, fever plan, malaria prevention | Low |

- Why readiness is higher than mission: ordinary fevers (malaria, dengue, heat) are likely in theater and each one triggers a rule-out that removes a Soldier from duty.
- **Anticipated developments.** Most likely: more cases found as testing expands, no spread to the exercise area. Worst plausible: spread to a major city or the trade corridor, with travel limits. Best plausible: contained within the original area. Indicators: case locations, health worker infections, new restrictions.
- **Unknown variables.** Outbreak location (moves both ratings; check [health ministry, WHO]); trend (moves likelihood); whether all 8 deaths are among the 13 confirmed; host-nation status.

**R: Recommendation.** (1) no travel to the affected country, on or off duty; (2) pre-departure medical brief; (3) enforce malaria prevention and vector protection; (4) early fever reporting with a defined isolation and evaluation plan; (5) confirm isolation, protective equipment, lab rule-out and evacuation with theater medical; (6) return screening per current policy; (7) a short troop and family information message (hand to the CERC skill). Recommended HPCON Alpha (current: [unknown]): a known regional hazard rules out "no known hazard", and limited exposure at the site fits "heightened awareness"; raise to Bravo if the health authority reports more cases with traceable local chains in the exercise area, to Charlie if transmission is sustained (untraceable cases or infected health workers); lower to HPCON 0 when the outbreak is declared over (see `references/protection-conditions.md`). Triggers: case in the exercise area or on the trade corridor; spread to a major city; health worker clusters; new travel limits. Decision: approve HPCON Alpha and continued planning on these measures; go/no-go when unknowns are confirmed.

**Appendix.** Verify: counts, location, trend, authority to set HPCON and the unit's official HPCON measures, current travel health notice, current command guidance (overrides this brief), disease facts (general knowledge), the risk matrix against the unit's own.

## Spoken script (3 minutes, about 400 words)

```
SITUATION. BLUF: as of [DTG], a Marburg outbreak is reported with thirteen
confirmed cases and eight deaths. I rate risk to the mission as low and risk to
force readiness as medium, both with low confidence, because we do not yet
know where the cases are. I recommend we prepare to proceed with enhanced force
health protection, and decide go or no-go once three unknowns are confirmed.

BACKGROUND. Marburg spreads through direct contact with the blood or body fluids
of someone who is sick or has died, or from bats in caves and mines. People
without symptoms do not spread it, and it is not airborne like flu. Our exercise
runs [dates], with [number] personnel, and trade links to the affected country
are strong.

ASSESSMENT. Mission: it is seldom likely that the outbreak changes our mission,
and the effect would be moderate: a delay or a restriction. Actual risk is low.
Perceived risk is medium among command and the host nation, a little above
actual.
Force readiness: it is occasionally likely that we lose people to fever
rule-outs, mostly from malaria or heat, not Marburg. The effect is moderate, so
actual risk is medium. Perceived risk is high among troops and families, well
above actual.
Already in place: [host-nation measures]. Proposed: the six measures I will list.
With them, residual risk drops to low for both.
What we expect next: more cases found as testing expands, but no spread to our
area. Worst plausible is spread to a major city. I will watch case locations and
health worker infections.
What we don't yet know: the outbreak location, which moves both ratings; the
trend, which moves likelihood; and whether the eight deaths are all among the
thirteen confirmed, which moves how severe we call it.

RECOMMENDATION. Six actions. One, no travel to the affected country, on or off
duty. Two, a medical brief before departure. Three, enforce malaria prevention.
Four, report any fever immediately, with an isolation plan ready. Five, confirm
isolation, protective equipment, and evacuation with theater medical. Six,
return screening per current policy.
I will re-brief you if a case appears in our area, spreads to a major city, or
infects health workers. These ratings are my judgment, and current command
guidance overrides my recommendations.
I recommend HPCON Alpha; we are at [level]. A regional hazard excludes
HPCON zero. I would raise to Bravo if local transmission chains are reported in our
area, and lower to zero when the outbreak is declared over.
Decision requested: approval of HPCON Alpha and continued planning on these measures.
```

Check length with `scripts/brief_timer.py` against the 3-minute budget.

## One slide

`scripts/build_slide.py --example` prints a `core.json` for this scenario. Build the slide with `python3 scripts/build_slide.py core.json brief.pptx`.
