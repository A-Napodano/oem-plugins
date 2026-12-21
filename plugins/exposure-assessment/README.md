# exposure-assessment

Plans and interprets an occupational exposure assessment: group workers into similar exposure groups (SEGs), plan sampling, compare results to a limit, rate the exposure category, and decide what to do next. Includes biological monitoring planning and a calculation script.

**For:** OEM residents and IH staff after a walk-through (see `ih-site-visit`) who need to turn hazards into an exposure decision.

## Hazard reference files
Dated, sourced files for **inorganic lead, manganese fume and isocyanates**: OSHA and NIOSH limits, sampling method numbers, health effects, medical surveillance, first aid, controls and regulations. They are drafts awaiting review by a qualified IH, and each lists what was not checked. See `skills/exposure-assessment/references/hazards/README.md` to update them.

## Your limits stay yours
The skill **does not contain TLVs or BEIs**, and has PELs and RELs only for the hazards above. You give it other values from your own references (your ACGIH book, the CFR, NIOSH) and it records the source, edition, units and notations next to each. ACGIH material is copyrighted, so this plugin never bundles it. `assets/limits-notes-template.md` is a form for your notes. Save your filled copy as `*.local.md`; the repo's `.gitignore` excludes those files.

## Try these prompts
- "I walked a welding shop. Help me set up SEGs and a sampling plan for manganese."
- "Here are 8 personal results and my TLV from the book. Is this group acceptable?"
- "How many of our 20 workers should I sample?"
- "12-hour shifts, 60 hours a week: how do I adjust the limit?"
- "Should I add biological monitoring for this solvent exposure?"

## What's inside
- Step-by-step workflow: intake, SEGs, limits, sampling, interpretation, biological monitoring, write-up.
- `scripts/exposure_stats.py` (Python standard library): lognormal statistics, 95th percentile, tolerance limit, exposure category, TWA, mixtures, extended-shift adjustment, sample size.
- `references/hazards/` and `scripts/check_hazards.py`: hazard data and its audit check.
- Templates: limits notes (local only) and an exposure summary.

## Works with
`ih-site-visit` (hands off here for the quantitative section), `osha-standard-referencer` (OSHA and NIOSH limits and surveillance triggers), `rca`, `command-risk-brief`.

## Limits
- Screening-level statistics; a qualified IH reviews decisions. Your program's rules (for example DA Pam 40-503) override this skill.
- Individual biological monitoring results are medical information and stay out of IH reports.
- A drafting and analysis aid, not official guidance. Verify every limit against its source.

## Feedback wanted
- Does the SEG and sampling guidance match what you'd do in the field?
- Is the acceptable / unacceptable / uncertain logic sound? Are the categories right for your program?
- Is entering limits from your book smooth, or would another form work better?
- What agents or situations should it handle that it doesn't?
