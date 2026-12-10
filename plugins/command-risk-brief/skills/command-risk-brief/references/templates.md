# Format templates

Render each format from the SBAR core (see SKILL.md Step 2). Bracketed text is a placeholder or a stage direction. Keep ratings, unknowns and the decision identical across formats.

## 1. Spoken script (SBAR order)

Header (not spoken): `[DTG] | [handling marking per local policy] | [briefer] | [audience] | [time] | Cleared by: [ ]`
First spoken line carries the full as-of stamp in words ("as of zero nine two one one eight Zulu, December twenty twenty-six").

```
SITUATION. BLUF: as of [DTG], [one-sentence situation]. I assess [mission risk]
and [force readiness risk]. I recommend [recommendation], and I need [decision]
by [time]. What we know: [2-4 confirmed facts, each with source and date].

BACKGROUND. [Only what the commander needs to interpret the facts: how the hazard
or event works, trend, and the exercise or mission context.]

ASSESSMENT.
Mission: actual risk is [rating], because it is [likelihood] that [event] and the
effect would be [severity]. [Confidence.] Perceived risk is [level] among [who];
that is [above/below] the actual risk, [one line on why].
Force readiness: actual risk is [rating], because [likelihood] and [severity].
Perceived risk is [level] among [who].
Already in place: [mitigations]. Proposed: [mitigations]. With these, residual
risk is [rating].
What we expect next: most likely [x]; worst plausible [y]; best plausible [z].
I will know which by watching [indicator].
What we don't yet know: [unknown 1], which moves [rating]; [unknown 2], which moves [rating]; [unknown 3], which moves [rating or decision].

RECOMMENDATION. [N] actions. One, [action, owner]. Two, [action, owner]. Three, [...].
I recommend [HPCON/FPCON] [level]; we are currently at [level or unknown]. That fits
because [descriptor words and facts]. I would raise it to [next level] if [trigger],
and lower it to [level] if [trigger]. At [level] the measures are [short list].
I will re-brief you if [triggers]. These ratings are my judgment applied to a
risk matrix, not calculated probabilities, and [current guidance from X]
overrides my recommendations.
Decision requested: [exact ask].
```

Spoken-delivery rules, each with its reason:
- Lead with the answer; a commander who is interrupted at minute one should already have the decision.
- One idea per sentence, and say numbers as you would speak them ("eight of thirteen"), because listeners cannot re-read.
- Say "I don't know yet" plainly and then say what is being done to find out; over-confidence is what costs trust.
- Say actual and perceived risk in separate sentences so the commander hears the gap.
- Spell out acronyms the audience does not use daily.

## 2. One slide (.pptx, built by script)

Deliver a `.pptx` file. Fill `core.json` from the core and run `scripts/build_slide.py core.json brief.pptx` (`--example` prints the JSON shape). The slide lays out as:

| Zone | Content |
|---|---|
| Header bar | Title; DTG and handling marking placeholder |
| BLUF banner | The BLUF |
| Left column | S Situation, B Background |
| Center | A Assessment table: one row per risk (Mission and Force readiness required, up to four), with Actual (likelihood x severity, rating), Perceived (level, who, above/below actual), and Mitigation then residual |
| Right column | R Recommendation (numbered), the recommended protection condition (level, current level, one-line rationale; optional), and the Decision requested |
| Bottom strip | Unknown variables, Anticipated developments, Triggers to re-brief |
| Footer | Cleared-by and verify placeholders; optional speaker notes carry the script |

Template: the zones are drawn inside whatever template is used (default `assets/slide-template.pptx`), scaled to its slide size and to `--margins`; theme fonts and colors carry through, and the Low/Medium/High/Extremely High rating colors never change. To adopt an organization's template, replace the asset or pass `--template`; see `assets/README.md`.

Rules: color shows rating only and is always paired with the rating word, so it survives a grayscale print; no paragraphs; every cell short enough to read from the back of a room. Check the output for text fit; the builder warns on likely overflow but is an estimate, so view the slide before presenting.

## 3. SBAR memo (AR 25-50 format, built as .docx by script)

Default: deliver a Word file, not text. Write the core as `memo.json` (`python3 scripts/build_memo.py --example` prints the shape) and run `python3 scripts/build_memo.py memo.json brief.docx`. The script fills `assets/AR25-50-memo-template.dotx` (the user's AR 25-50 template; swap in a unit template with `--template`, provided it keeps the same structure). It sets the letterhead, office symbol and date, MEMORANDUM FOR and SUBJECT lines, numbered paragraphs, signature block and enclosures, and reports the word count against the 450 cap.

AR 25-50 rules the script enforces or relies on (from the template's own guidance):
- Office symbol at the left margin and date at the right ("9 December 2026"); "MEMORANDUM FOR RECORD" or the addressee; "SUBJECT: ..." line.
- Number paragraphs 1., 2., ... only when there is more than one. Subparagraphs: a., (1), (a); at most three levels of subdivision; a paragraph that is subdivided needs at least two subparagraphs (never a lone "a." without "b.").
- Single-spaced, blank line between paragraphs, no tables in the body (use subparagraphs for the risk rows).
- Last paragraph is the point of contact. Signature block five single spaces below the last paragraph; "Encl" (or "2 Encls") sits flush left on the first signature line.
- First page carries the letterhead; later pages carry office symbol, subject and page number.

SBAR mapping (paragraph lead-ins in bold):

```
1. Situation. BLUF: [assessment, recommendation, decision requested]. Confirmed: [facts, source, as-of DTG].
2. Background. [One or two sentences of context.]
3. Assessment.
   a. Mission. [Likelihood x severity = rating; confidence; perceived (who); mitigations in place / proposed; residual.]
   b. Force readiness. [Same fields.]
   c. Anticipated developments. [Most likely; worst plausible; best plausible; indicators.]
   d. Unknown variables. [Each moves a rating; who resolves it; by when.]
4. Recommendation.
   a. [Action, owner, timing.]
   b. [Action, owner, timing.]
   c. Recommended HPCON [level] (current: [level]). Why: [descriptor words, source]. Raise to [level] if [trigger]; lower to [level] if [trigger]. Measures: [official / proposed].
   d. Decision requested: [exact ask, decision-by time].
5. Items to verify. [One line naming each item.]
6. POC. The point of contact for this memorandum is [RANK Last, First] at [phone or email].
```

Rules specific to this skill: the matrix word for severity (Moderate) and risk (Medium) stay distinct; handling and classification markings are placed in Word per local policy, not generated; letterhead, office symbol and signature fields stay as bracketed placeholders until the user supplies them. Length: about 400 words, cap 450. Shrink Background to one or two sentences first (keep every SBAR paragraph), then perceived-risk detail, then secondary actions. Keep a one-line verify list that names the items.

If the unit prescribes a different memo format, pass its template with `--template` or map these fields into it by hand; do not invent a format that conflicts with local policy.

## 4. Likely-questions block

Five questions, 15-second answers, in the commander's likely order of concern. Always include: the hardest "why proceed / why not wait" question, a "what is the worst case" question, and a "what do you need from me" question. Answers state ratings and unknowns the same way the brief does.
