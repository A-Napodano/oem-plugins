---
name: command-risk-brief
description: Build a decision or risk brief for a commander or other senior leader about a specific threat, event or plan, from one shared SBAR core rendered as a timed spoken script, a one-slide .pptx, and/or an AR 25-50 BLUF memo (.docx). Rates risk to the mission and to force readiness by likelihood x severity (actual and perceived), and recommends an HPCON or FPCON level with triggers. Use when the user must brief or advise a commander, CO, XO, MTF or installation commander, or director on an outbreak, health hazard, disaster, incident, exercise or deployment go/no-go, or says SBAR, BLUF, 3-minute brief, one-slider, or decision brief. Not for routine recurring updates (working-group status, morning or stand-up briefs), press or public messaging (use cerc-crisis-communicator), lectures, operation orders, staff studies, or data analysis.
---

# Command Risk Brief

**Scope.** A **decision or risk brief**: a leader must decide or direct something about a specific threat, event or plan, and the brief rates risk to the mission and to force readiness. Not for routine recurring updates (working-group status, morning or stand-up briefs), which have no decision and no risk rows: say it is outside this skill and offer a plain BLUF update built by hand.

The brief is built from one core (the same facts, ratings and recommendations), then rendered as a script, slide and/or memo. Building the core first keeps the formats consistent; drafting each separately lets them drift apart. The user supplies the facts and the clinical, operational or legal judgment; you supply structure, wording, timing, and a clear line between what is known and what is not.

## Step 1: Intake (infer first, ask little)

Extract from the request, and list what you assumed in one short line:

- **Audience and decision**: who is briefed, and what is asked of them (approve, decide, note, direct).
- **Time**: minutes available. Default 3. This sets the word budget (see Timing).
- **Formats**: script, one slide, memo. If none was named, build the script and offer the other two in one line; a brief is usually spoken, and the other formats are cheap to add from the core.
- **Frame**: SBAR by default (see Step 2). Use another frame only if the user or the unit prescribes one, or the brief is a pure comparison of courses of action; say which you chose.
- **As-of time**: run `date -u +"%d%H%MZ %b %y"` and upper-case the month (for example `091945Z DEC 26`). Use it as the "current as of" stamp. A brief with no stamp cannot be judged stale or fresh. In a spoken script, say the stamp in full on the first line (digits, zone, month and year: "zero nine two one one eight Zulu, December twenty twenty-six"); a shortened spoken stamp cannot be matched to the written one.
- **Handling and clearance**: leave a placeholder for handling markings and for who clears the brief. Never assert a classification or marking; the user's local policy decides it.

If the audience, the decision, or the format cannot be inferred, ask one short question and proceed on a stated assumption if no answer comes.

## Step 2: Build the core (SBAR)

Write the core first, then render from it. SBAR (Situation, Background, Assessment, Recommendation) is the frame because it ends on a recommendation and puts the judgment in one place; the BLUF opens Situation so the answer comes first.

**S: Situation**
- **BLUF**: one to three sentences: the assessment, the recommendation, the decision requested.
- **Facts**: confirmed facts only, each with source and as-of date.

**B: Background**
- What the audience needs to interpret the facts: how the hazard or event works, history or trend, and the mission or exercise context (what, where, when, how many). Keep it to what changes a decision; cut the rest first when time is short.

**A: Assessment** (the core of the brief)
- **Risk matrix**, with at least these two rows in every brief (the audience always needs both):
  - **Mission**: can the unit accomplish its objectives?
  - **Force readiness**: will personnel and capability be ready and available (health, availability, medical capacity, return-to-duty)?
  Add rows the audience asked about (for example spread to the area of operations), up to four on a slide; more go in the script and memo only.
- Each row has **actual risk** and **perceived risk**, rated separately:
  - *Actual*: derived from **likelihood x severity** using the matrix (see Risk rating). Give both inputs, then the rating, then confidence (Low / Medium / High).
  - *Perceived*: how concerned the relevant people are (command, troops, families, host nation, media), rated Low / Medium / High with who and why. Note whether perception is above or below actual. Perception above actual drives morale, rumor and decision pressure; below actual risks complacency. Both are readiness issues in themselves, and the outward messaging for them belongs to `cerc-crisis-communicator`.
- **Mitigation efforts**: what is already in place (by the unit, the host nation, health agencies) and what is recommended, with the **residual risk** after mitigation. Mark which mitigations are in place and which are only proposed; a commander must not assume a proposed measure already exists.
- **Anticipated developments**: what is likely to happen next, over the time that matters (next 24 to 72 hours, and the exercise or decision window). Give the most likely course, the worst plausible, and the best plausible, with the indicator that would show which is unfolding. Label these as judgment.
- **Unknown variables**: each unknown with why it matters (which rating it would move), who or what could resolve it, and by when if known. Unknowns are information the commander needs, so name them early. This holds in every format, including a 3-minute script: each unknown names the rating or decision it would move, because an unknown with no stated effect cannot be prioritized.

**R: Recommendation**
- Numbered actions, each with an owner and timing in brackets if unknown.
- **Protection condition** (when the commander sets or could set one, which covers most health and security threat briefs): recommend one specific level (HPCON for health hazards, FPCON for security threats) with the reason, the triggers to raise and lower it, and the measures at that level. See `references/protection-conditions.md`. Skip it for briefs where no such level applies.
- **Triggers**: observable events that would make you re-brief, escalate or reverse the recommendation.
- **Decision requested**: the exact ask, with a decision-by time if one exists (include "approve [HPCON level]" when one is recommended).

**Appendix (not part of SBAR, used in all formats):**
- **Likely questions**: about five, with 15-second answers, including the hardest ("why proceed?" or "why not wait?").
- **Verify list**: items to confirm, with the authority for each (current guidance, a surveillance source, a medical or legal reviewer).

### Protection condition

Recommend one level when the commander sets or could set one: HPCON for health hazards, FPCON for security threats. Write the scale with the level ("HPCON Alpha"), use only the levels 0, Alpha, Bravo, Charlie, Delta (never "HPCON 1"), tie the choice to the descriptor words and the risk ratings, and give raise and lower triggers. First pick the hazard profile in `references/protection-conditions.md` (it says which controls carry the weight when the hazard does not spread through the community). Measures from the DoD explainer are "official"; your additions are "proposed". Authority to set a level comes from the chain of command. "Sustained" transmission means HPCON Charlie (the user's decision); lead with the observable event and name the source.

### Risk rating

Rate every risk by **likelihood x severity** from the matrix, never by feel or memory: print it with `python3 scripts/build_slide.py --print-matrix`. `references/risk-rating.md` covers choosing inputs and using the unit's own matrix. If an input is genuinely unknown the rating is "Not yet assessable" with the reason, and the unknown goes on the unknowns list.

### Facts, judgment and policy

- Case or incident facts come from the user. Use bracketed placeholders for anything specific they have not given you (counts, places, dates, names, policy numbers). A smooth brief with a wrong number is worse than a brief with a visible gap.
- General domain knowledge (how a disease spreads, how a hazard behaves) may be used, but list it under "Verify list" as general knowledge to check against current authoritative sources, because the user is accountable for what the commander hears.
- Where official guidance exists, say it overrides your recommendations. You do not know the current directive; the user's chain of command does.
- Ratings are judgment applied to a matrix, not calculated probabilities. Say so once in the brief.

### If asked to soften a rating

Do not write "no risk" when the risk is not zero. Offer the strongest honest wording ("low, with medium confidence, because X is not yet known") and say why: a commander who is surprised later stops trusting the briefer. The user decides.

## Step 3: Render the formats

Read `references/templates.md` for the exact layout of each format, then render from the core. Read `references/worked-example.md` only to see a finished core and script (a few-facts threat scenario; do not copy its content into an unrelated brief).

- **Script**: SBAR order, BLUF first, short sentences, spoken numbers, explicit signposts ("Three recommendations"). Convey uncertainty with a fixed pattern: "what we know... what we don't yet know... my judgment is...". Check length with `scripts/brief_timer.py`.
- **One slide: deliver a `.pptx`, not a text layout.** Write `core.json` (`python3 scripts/build_slide.py --example` prints the shape), run `python3 scripts/build_slide.py core.json brief.pptx`, and send the file. The script derives ratings from likelihood and severity, requires the Mission and Force readiness rows, and warns on overflow. Template options are in `references/templates.md` and `assets/README.md`. If python-pptx is unavailable, use another pptx tool from the same core and say so; never describe the slide in text unless asked. Keep cells to about twelve words. Say whether you could view the rendered slide; if not, tell the user to check fit in PowerPoint.
- **Memo: deliver a `.docx` in AR 25-50 format.** Write `memo.json` (`python3 scripts/build_memo.py --example`), run `python3 scripts/build_memo.py memo.json brief.docx`. SBAR order, BLUF first, one page. Leave letterhead, office symbol, signature and POC as bracketed placeholders unless supplied, and tell the user to check the file in Word. Format rules and `--template` are in `references/templates.md` section 3. If Python or lxml is unavailable, use the docx skill from the same core and say so.

All three must carry the same ratings, the same unknowns and the same decision. After rendering, compare them against the core and fix any mismatch before delivering.

## Timing

The spoken pace for a brief is about 130 to 150 words per minute. Word budgets:

| Time | Words (at ~140 wpm) | What to cut first |
|---|---|---|
| 1 min | ~140 | everything except BLUF, top two ratings, decision |
| 3 min | ~420 | hazard background; secondary recommendations; perceived-risk detail |
| 5 min | ~700 | nothing essential; add one risk detail |
| 10 min | ~1,400 | add Q&A and a contingency |

Run the script text through the timer. It counts spoken words only, ignoring headings, bracket markers and stage directions, and reports minutes at slow, normal and fast pace:

```
python3 scripts/brief_timer.py script.txt --minutes 3
```

If the script runs over, cut in the order in the table; do not speed up the delivery.

**Memo length.** About 400 words, cap 450 (`build_memo.py` reports the count; for a text draft use `scripts/brief_timer.py memo.md --memo`). If over, shrink Background to one or two sentences (never delete it: all four SBAR headings stay), then perceived-risk detail, then secondary recommendations. Always keep the BLUF, ratings, unknowns, the decision, and a one-line verify list that names the items ("Verify: dose count, logger data, manufacturer ruling").

## Step 4: Deliver

1. The rendered format(s), clearly separated; the slide as an attached `.pptx`.
2. Under it: the assumptions (as-of stamp, audience, time, frame), the verify list, and the unknowns that drive the ratings.
3. At most four numbered questions that would change the brief, each with a clause on what it would change. On a revision turn, ask only what is still open.
4. Offer the formats you did not render, once.

## Hand-offs

- Public, press, troop-wide or community messaging is a different job with different principles (empathy, stigma, plain language). Hand that to `cerc-crisis-communicator`. If the brief shows a gap between perceived and actual risk that needs a message, build the brief here, then note that the outward message belongs there.
- This skill is invoked from `cerc-crisis-communicator` when the audience is explicitly a commander or senior leader and the task is a decision brief. Start at Step 1 using what was already gathered; do not re-ask.
