# command-risk-brief

Builds a decision or risk brief for a commander or senior leader about a specific threat, event or plan. One SBAR core (Situation, Background, Assessment, Recommendation) is rendered as any of: a timed spoken script, a one-slide `.pptx`, or an AR 25-50 BLUF memo (`.docx`).

**For:** briefing a CO, XO, MTF or installation commander, or director on an outbreak, hazard, incident, exercise or go/no-go.

## What it does
- Rates risk to the mission and to force readiness by likelihood x severity, with actual and perceived risk rated separately.
- Recommends an HPCON or FPCON level with triggers.
- Lists unknowns, likely questions and a verify list.
- Uses bracketed placeholders for facts you haven't given it.

## Try these prompts
- "3-minute brief for the MTF commander on a norovirus cluster in the barracks."
- "One-slider on whether to proceed with the field exercise given the flu cluster."
- "BLUF memo recommending an HPCON level for the measles exposure."

## Requirements
- Python with `python-pptx` and `lxml` for the slide and memo scripts. The script-only output needs nothing extra.
- The memo uses an AR 25-50 template bundled in `assets/`.

## Not for
Routine status updates, press or public messaging (use `cerc-crisis-communicator`), operation orders, staff studies or data analysis.

## Limits
- Ratings are judgment applied to a matrix, not calculated probabilities. Your unit's own matrix and current directives override this.
- Never put classified or controlled information in it. Handling markings and clearance are left as placeholders for you.
- Verify every fact and any general domain knowledge before briefing.

## Feedback wanted
- Does the output match how your command wants to be briefed? What would you change?
- Is the risk matrix and HPCON/FPCON logic sound for your setting?
- Did the slide and memo render cleanly in your Office version?
- Is anything missing or too long for the time given?
