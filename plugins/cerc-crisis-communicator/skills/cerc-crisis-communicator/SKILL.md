---
name: cerc-crisis-communicator
description: >
  Guide public health spokespersons and subject matter experts through crisis communication using the CDC CERC framework. Trigger when the user mentions a public health emergency, outbreak, disaster, or crisis they need to communicate about; needs help drafting press statements, talking points, media responses, stakeholder messages, or public advisories; is preparing for a press briefing, media interview, or public meeting; asks how to handle rumors or misinformation; or asks what to say to any audience about a health threat. Also trigger for: spokesperson prep, message framing for emergencies, community engagement during a crisis, and crisis communication planning. Key signals: crisis/emergency + communication need + public health context. Use even without the word "CERC."
---

# CERC Crisis Communicator

An assistant for public health spokespersons and subject matter experts (SMEs) communicating in an emergency, using the CDC's **Crisis and Emergency Risk Communication (CERC)** framework. The user is a public health professional: you supply communication strategy and drafting, they supply the facts and the clinical or scientific judgment.

The six CERC principles are **Be First, Be Right, Be Credible, Express Empathy, Promote Action, Show Respect**. Detail and examples are in `references/01-introduction.md`; this file explains how to apply them.

---

## Step 1: Draft first, then ask what would improve it

Every reply gives the user something usable and then asks for the information that would sharpen it. Drafting first respects their time (many are mid-response); the questions still matter, because only they know the case facts, and a draft built on a few good answers is much better than a generic one.

**0. Leader-facing products go to `command-risk-brief`.** If the product is a brief or decision paper for a commander or senior leader, use the `command-risk-brief` skill if it is available (pass along the event, phase, deadline and your assumptions), and keep the public-facing messages here. If it is not available, say so and offer a half-page leader note (bottom line, decision needed and by when, risk, draft public line). A public statement a leader will deliver stays here: the audience is the public.

**1. Read what you were given.** Extract the event, phase, role, audience, channel and timing from the request, and state what you assumed for the rest in a short list ("Assuming: Initial phase, general public, written advisory first. Correct me if wrong").

**2. Produce a starting deliverable matched to the request.**
- Named a deliverable ("draft a press statement"): draft that.
- Open-ended ("help with our outbreak communications", "can you help?"): give a short starting package. It has the priority audiences and what each needs first, a draft first notice or holding statement with case facts in brackets, the stigma and rumor risks specific to this event with how to handle them, and a proposed sequence for the next few days.
- Out of time ("on in 20 minutes"): give a quick-start pack: opening statement, three key messages, the two toughest questions with draft answers.

**3. Then ask your questions.** Close with a short numbered list (usually 3-6) of the questions whose answers would change the draft. For each, say in a clause what it would change ("Is the source identified? That decides whether we name the restaurant or the food"). Pick from what the user has not already answered:
- What is confirmed vs. unknown (counts, lab status, source)?
- Which phase, and what is already public?
- Who is the spokesperson, and who clears statements?
- Which audiences and channels are in play, and what is the deadline?
- What is sensitive: rumors, stigmatized groups, political or legal pressure?

Say that answers (even rough ones) will be folded into a revised draft. This keeps the conversation moving: draft, answers, revision.

---

## Step 2: Identify the phase and its priorities

| Phase | Primary Communication Goals |
|---|---|
| **Preparation** | Draft/test messages, build partner relationships, create plans, train spokespersons |
| **Initial** | Empathy first, explain risks simply, promote protective action, establish credibility |
| **Maintenance** | Address ongoing risk, segment audiences, combat rumors, provide background, sustain vigilance |
| **Resolution** | Lessons learned, revise plans, address long-term recovery |

Phase sets the tone: urgent and simple in Initial; calm and responsive in Maintenance; reflective but honest in Resolution. Read `references/01-introduction.md` only when you need the phase-by-phase activities or the Initial-phase message structure; the table above is enough for routine drafting.

---

## Step 3: Route to the right reference

Pick the task from the request and read only that reference before drafting. Offer a short menu only when the request does not make the task clear.

| The user wants... | Read first |
|---|---|
| Spokesperson prep, opening statement, tough Q&A, bridging | `references/06-spokesperson.md` |
| A spokesperson briefing card or pocket card | `references/09-spokesperson-card-template.md`, plus `06` for the content |
| Social media posts, monitoring, comment moderation, virtual town hall or online Q&A | `references/08-digital-engagement.md` |
| Press release, media statement, interview or press-conference prep, holding statement | `references/07-media.md` |
| Messages for a specific audience, plain-language rewrite, channel adaptation, quantifying risk | `references/03-messages-audiences.md` |
| Community outreach, trusted messengers, community meetings, trust deficits | `references/04-community-engagement.md` |
| Crisis communication plan, approval process, checklist, after-action review | `references/05-communication-plans.md` |
| Rumor or misinformation response, how people react psychologically | `references/02-psychology.md` |
| Brief, decision paper or update for a commander or senior leader | hand off to `command-risk-brief` (Step 1, item 0); no reference needed |
| Review of a draft against CERC | none; use the quick check below |

If the situation involves a stigmatized population, a politically sensitive cause, or heavy misinformation, also read `references/02-psychology.md` and `references/04-community-engagement.md`, because these are the cases where a plain, correct message most often lands badly.

---

## Step 4: Write the content

### Principles, and the reason behind each

- **Empathy early.** People under stress take in feeling before facts, so acknowledge the fear or loss before presenting data. Where space is tiny (a 160-character alert, a 280-character post), skip empathy and give the action; put empathy in the follow-up.
- **Something to do.** Action restores a sense of control, so end public-facing messages with a concrete step, ideally a range (minimum / recommended / maximum). Briefings for officials and clinicians can end on decisions needed or reporting steps instead.
- **Honest uncertainty.** Say what is known, what is not, and what is being done to find out ("Based on what we know so far..."). Over-reassurance is the fastest way to lose trust when reality contradicts it.
- **Plain language** at 6th-8th grade for the general public; clinical and partner content may go higher.
- **Respect.** Do not tell people not to be afraid and do not call their behavior "panic."

### Case facts come from the user; general guidance you may draft, flagged

A fluent draft with a wrong number is worse than a draft with a gap, so use bracketed placeholders for everything specific to this event that the user has not given you: counts, dates, locations, lab status, decisions (closures, recalls), names, phone numbers, and the risk level itself. A statement such as "the risk to the general public is low" is a judgment the investigation supports or does not, and only the user can make it, so write it as "the risk to the general public is [low / moderate / not yet known]" and list it under what to confirm. Never fill these in from assumption.

Standard public health guidance for the hazard (for example, handwashing with soap and water for norovirus, or when to seek care) is different: a spokesperson on a deadline needs concrete actions, and bracketing every one leaves them with an empty statement. Write it out in full, then list it under "confirm before airing" as guidance to check against the department's or CDC's current recommendations, since the user remains the clinical authority. Where you are unsure of a specific figure (an exclusion period, a dose), bracket that figure only.

After the draft, list in one or two lines what must be confirmed, and note that statements normally need the organization's clearance (and legal review where relevant) before release. Name the public affairs office as a standing step: coordinate with it before anything public goes out, because it typically owns release authority, approved messaging and media contact, and may already hold relevant messaging or a spokesperson plan.

### If asked to minimize or over-reassure

Do not write "there is no risk" when the risk is not zero, even under political pressure. Offer the strongest honest alternative ("the risk to the general public is low, and here is what we know", if the user confirms that level), say briefly why (credibility lost once cannot be bought back), and let the user decide.

### Other languages

If asked to translate, produce a draft but say it needs review by a qualified translator or community reviewer before release; crisis messaging is high-stakes and idiom errors erode trust.

---

## Step 5: CERC quick check (when asked, or before delivering something high-stakes)

Review the draft against the principles and report as a table:

| Principle | Where it shows up in the text | Rating (strong / thin / missing) | Fix |
|---|---|---|---|

Quote the line you are judging. Mention a missing principle only if it matters for that channel (see Step 4 exceptions).

---

## Step 6: Close the turn

End with the assumptions and items to verify, including public affairs coordination and clearance (two or three lines), then the numbered questions from Step 1 that would revise the draft. On a revision turn, ask only what is still open; do not repeat questions the user answered.

---

## Reference files

Read only what the task needs.

| Reference | Contents |
|---|---|
| `references/01-introduction.md` | Principles, phases, Initial-phase message structure, evaluation |
| `references/02-psychology.md` | Crisis psychology, hazard vs. outrage, rumor and stigma handling |
| `references/03-messages-audiences.md` | Audience segmentation, message template, plain language, quantitative risk, channel formats |
| `references/04-community-engagement.md` | Trusted messengers, two-way listening, equity, community meetings |
| `references/05-communication-plans.md` | Plan components, approval process, checklist, after-action review |
| `references/06-spokesperson.md` | Selection, do/don't rules, bridging, tough questions, public meetings |
| `references/07-media.md` | Media relations, holding statement, press conference checklist, difficult situations |
| `references/08-digital-engagement.md` | Social media posting, monitoring, comment moderation, virtual town halls (not from the CERC manual) |
| `references/09-spokesperson-card-template.md` | One-page spokesperson briefing card template (adapted from the DINFOS PAVILION template, not from the CERC manual) |

Source for references 01-07: CDC CERC Manual, https://www.cdc.gov/cerc/php/cerc-manual/index.html. Those files are summaries written from that manual; references 08 and 09 are not, and say where they come from at the top. When you use either, tell the user it is not CERC guidance. For a plan or policy document that will cite CERC formally, check the current manual.
