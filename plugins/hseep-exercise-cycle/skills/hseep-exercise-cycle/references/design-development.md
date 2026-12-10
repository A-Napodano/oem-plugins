# Design and Development

Read this when the user is planning an exercise. Source: HSEEP 2020, Chapter 3. Doctrine page references are given as (3-n) where useful.

## Contents
1. Foundation: what to review before designing
2. Planning meetings
3. Planning team and positions
4. Purpose, scope, objectives
5. Evaluation parameters
6. Scenario
7. Documentation
8. Logistics: discussion-based
9. Logistics: operations-based
10. Facilitation and control
11. Safety and security
12. Timeline
13. Funding and resources
14. Media and public affairs
15. Design completeness check

## 1. Foundation

Before designing, the planning team reviews:
- Senior leader intent and guidance
- Integrated Preparedness Plan (IPP) and program priorities
- Relevant AAR/IPs from real incidents and earlier exercises
- Program reports from the exercise program manager
- THIRA or other threat, hazard and risk assessments (or a hazard vulnerability analysis)
- Stakeholder Preparedness Review or other capability assessments
- The organization's plans, policies and procedures
- Grant or cooperative agreement requirements

Ask the user which of these exist and get the relevant ones in front of you. If the user has none (common in small organizations), the foundation can be as simple as: why now, which plan is being tested, what went wrong last time, and what the boss wants.

## 2. Planning meetings

Meetings are the structured milestones; much of the work happens between them. Not every exercise needs every meeting. Fix the schedule at the first meeting, circulate minutes with the next date, and distribute drafts ahead of each meeting.

| Meeting | Purpose | Key outputs |
|---|---|---|
| **Concept and Objectives (C&O)** | Formal start. Identify scope and objectives. Can be combined with IPM for simple exercises | Exercise concept, timeline, extent of participant play, team members, planning schedule and meeting dates |
| **Initial Planning Meeting (IPM)** | Refine scope and objectives; start of development | Clear objectives and aligned capabilities, initial capability targets and critical tasks, scenario variables, participating organizations, draft documents started, SMEs identified, task list with owners and dates |
| **Midterm Planning Meeting (MPM)** | Develop scenario details and timeline; check product development | Reviewed drafts, draft facilitator guide or C/E Handbook with EEGs, scenario with injects (if no MSEL meeting), site agreed, logistics needs identified, MSEL and FPM dates |
| **MSEL Meeting** (operations-based) | Build the MSEL in detail | Injects and delivery timeline, responsibilities for remaining events, revised scenario documents |
| **Final Planning Meeting (FPM)** | Formal end of planning; approve documents and logistics | Final approval of documents, open issues resolved, logistics confirmed. **No major changes to design, scope or documentation at or after the FPM** |

Agendas and outputs are in `assets/planning-meeting-agendas.md`. At every meeting after the first, **re-engage senior leaders** to confirm alignment with their intent.

Scaling: for a small tabletop, run one combined C&O/IPM and one combined MPM/FPM. For a large functional or full-scale exercise, run the full series plus a MSEL meeting, often with several MSEL sessions.

## 3. Planning team and positions

The team manages design, development, conduct and evaluation. Keep it a manageable size but representative of each participating organization or discipline. Include community representatives and people with disabilities and access and functional needs throughout planning. Planning team members are **trusted agents** and typically not players.

Use a coherent structure regardless of size; the same person can hold several roles in a small exercise.

| Position or function | Responsibility |
|---|---|
| Exercise Director | Strategic oversight of the HSEEP cycle for this exercise |
| Planning Team Lead | Manages the team; coordinates with the Director and senior leaders |
| Safety/Security | Ensures safe, secure conduct |
| Design and Development | Compiles background and facilitation/control materials; scenario expertise |
| Scenario | Builds the event outline or timeline |
| Facilitation (discussion-based) | Facilitator guide, recruits and trains facilitators |
| Control (operations-based) | Control structure, MCC, venue control, simulation; co-writes C/E Handbook |
| MSEL | Designs timeline and events |
| Modeling and Simulation/GIS | Models and simulation tied to scenario and ground truth |
| Evaluation | Overall evaluation construct, evaluation staffing, EvalPlan, EEGs |
| Resource Support | Logistics, administration, facilities, finance |

When asked for a team roster, offer a table with columns: position, name or TBD, organization, backup, and meeting attendance. Flag any position with no owner.

## 4. Purpose, scope, objectives

**Purpose** comes from the IPP, existing plans, risk assessments, prior AAR/IPs, and grant requirements. Ask for the one-sentence reason this exercise exists.

**Scope** "right-sizes" the exercise to the objectives and the resources available. Elements: exercise type, participation level (who, when, how many, extent of play agreement), location, duration, and other considerations. Document **assumptions and artificialities** (what is simulated, what is out of play) so evaluators and players do not mistake them for findings.

**Objectives.** Select a reasonable number, linked to program priorities and aligned to **capabilities** (use FEMA Core Capabilities where the user's organization does; otherwise the relevant capabilities for their sector, for example public health or healthcare preparedness capabilities). Each objective should be **SMART**: specific, measurable, achievable, relevant, time-bound.

Doctrine's example: "Demonstrate the ability of Central City staff to receive, develop, and disseminate a public alert utilizing Central City's notification system regarding a HAZMAT spill within 15 minutes of initial notification, in accordance with the Communications Annex in the Emergency Operations Plan."

### Objective quality test

For each draft objective, check and rewrite until all pass:
- **Action verb**: demonstrate, assess, validate, coordinate, activate (not "understand" or "be aware of" unless a seminar).
- **Who** performs it.
- **Standard**: a time, quantity, or plan section it is measured against.
- **Observable**: an evaluator could see or record evidence in the exercise.
- **Linked**: traces to a capability and to a plan or procedure.
- **Right-sized**: achievable within the exercise's duration and extent of play.

### Keeping the list short

If the user supplies more than five objectives, do not just accept them. Offer three moves: **merge** overlapping objectives, **defer** some to a later exercise in the series, and **demote** some to "observations of opportunity" that evaluators may note without formal evaluation. Explain that every objective needs a scenario thread, an EEG, trained eyes and AAR space, so each extra one multiplies cost.

## 5. Evaluation parameters

Start early. Once objectives are aligned to capabilities, identify the linked **capability targets** (a critical task plus an impact plus a timeframe) and **critical tasks** (the specific actions needed). These guide the scenario, the discussion questions or MSEL, and the EEGs. See `evaluation.md`.

## 6. Scenario

A scenario is a model or outline of simulated events that drives discussion or action. It should be **plausible, realistic and challenging**. Elements: conditions allowing players to demonstrate the objectives; technical details (date, time, damage, weather, population affected); and a general context or narrative.

Workflow:
1. Choose the hazard or threat from the user's THIRA/HVA or most likely risks.
2. Set scenario variables: threat, scope, venue, conditions, time of day/week/season, concurrent events.
3. Have SMEs vet it for technical realism.
4. **Trace each event to an objective** (an event table: event, objective, capability/critical task, expected player action). Delete or rework events that trace to nothing; add events for objectives with no thread.
5. For discussion-based exercises, break the scenario into **modules** (for example: initial notification, escalation, response coordination, recovery), each with a short narrative update and 3-6 discussion questions tied to objectives.
6. For operations-based exercises, build a **timeline and MSEL** with injects, expected actions and contingency injects. Maintain a **ground truth** document of details that must stay consistent.
7. Consider **modeling and simulation** where reality is hard to achieve (disease spread, plume, radiation).
8. Plan for adaptation (pearl 4): where players are likely to diverge, add contingency injects or facilitator prompts, and decide in advance which scenario facts are fixed and which can flex.

Ask the user: how much realism versus how much control do you want? Is there any sensitivity (real local incident, community trauma, a hazard that distresses players) the scenario should avoid or handle with care?

## 7. Documentation

Choose documents to match type and scale. For a small exercise, one combined document may cover several of these.

**Discussion-based**: Situation Manual (SitMan, the core document), Player Handout ("placemat"), Facilitator Guide, Presentation, Exercise Evaluation Guide(s), Participant Feedback Form.

**Operations-based**: Exercise Plan (ExPlan, general info and objectives, **no scenario detail**), Player Handout, Ground Truth, Controller/Evaluator Handbook, Master Scenario Events List, Extent of Play Agreement, EEG(s), Control Staff Instructions (COSIN, large exercises), Evaluation Plan (EvalPlan), Participant Feedback Form.

**Other, as applicable**: table tents, name badges, liability waiver (actors; parental signature for minors), photo consent, weapons and safety policy, symptomology cards, press release, sign-in sheets.

Document hygiene: mark everything as exercise material, apply classification or sensitivity handling, make materials accessible (large print, captioning, interpreters), and control distribution by audience.

MSEL events are of three types: **inject** (introduced by control staff on behalf of non-playing entities), **contingency inject** (introduced if an expected action did not occur), and **expected action** (what players should do). Official MSEL columns: Event, Date, Time, Category (ExPA, Inject, Contingency Inject, Other), Inject Mode (In Person, Fax, Phone, Electronic Mail), Synopsis (20 words or less), From, To, Message, Expected Action, Responsible Organization, POC/Author, Comment. `assets/msel-template.csv` keeps these and adds Exercise Objective, Capability/Critical Task and Actual Time Delivered so every event traces to an objective. Also see `references/official-templates.md`. Use short format (one row per event) for quick reference and long format (detailed descriptions and scripted language) for actors and simulators. If activity happens earlier than scripted, note the time and do not interrupt play.

## 8. Logistics: discussion-based

Facility and room (enough tables and chairs; U-shape or breakout layout; acoustics; accessibility; fire-marshal capacity; power, internet and cell coverage), audio/visual with a named owner, supplies, food and refreshments (check funding rules), registration and badging, table tents and breakout signage, parking, escorts and a designated area for media and VIPs.

## 9. Logistics: operations-based

Everything above plus: exercise areas (play area, response route, assembly area, master control cell, venue control cells, simulation cell, EMS area, observer and media area), supplies including vests and signage, hydration and relief stations, parking and transportation to pre-position people, actors (liability waiver, instructions, symptomology cards), and escorts for media, public affairs and VIPs.

## 10. Facilitation and control

**Discussion-based**: decide how many facilitators/presenters, a Lead Facilitator, plenary or breakout format (functional versus organizational groupings), note takers, and a facilitator walkthrough before the event. Facilitators must know the plans being discussed.

**Operations-based**: put at least one controller at every venue where possible (controller-evaluator dual roles are acceptable under resource limits). Define Lead Controller, MSEL Manager, SimCell controllers, Ground Truth Advisor, venue controllers, observer/media controller, assembly area controller, safety/security controller, and a communications plan (in the C/E Handbook or COSIN). Provide controller training covering design, objectives, MSEL, delivery methods, venues, timeline, communications and evaluation criteria. Use separate control cells with security firewalls if classified and unclassified information are both in play.

## 11. Safety and security

Treat these as design inputs, not afterthoughts.

Safety:
- Appoint a safety (and, if needed, security) controller; for operations-based exercises with field play, this is essential.
- Dedicate real-world medical and emergency procedures separate from exercise play, and tell everyone how to declare a **real emergency** (a standard phrase, a radio call, a PauseEx/EndEx process).
- Address weather, heat stress, cold, fatigue, hydration, traffic, props and special effects (trained, licensed staff and permissions required), and crowd or public safety.
- A written **weapons and safety policy** where applicable, coordinated with legal and safety offices; site security staff may remain armed per policy.
- A **contingency process to halt, postpone or cancel** if real-world incidents threaten mission performance; the Exercise Director and team convene and communicate the decision formally.
- Accessibility and inclusion: venue access, accommodations, quiet space, and care around traumatic scenario content.

Security:
- Information security: classify and mark materials, control distribution, trusted-agent discipline, and secure storage and disposal.
- Physical security: site access, badging, perimeters, law enforcement coordination where appropriate.
- Operational security: public announcements must not reveal scenario detail; media escorted and kept in designated areas; avoid recording sensitive discussions.
- Clearances: identify any clearance requirements for planners, controllers and evaluators.

## 12. Timeline

Work backward from the exercise date and the AAR/IP due date. Ask for both. A basic backward plan for a medium exercise:

| Milestone | Typical placement (adjust to scale) |
|---|---|
| C&O / IPM | Far enough out to schedule everything else |
| Draft objectives and scenario outline | Soon after IPM |
| MPM and draft documents | About mid-point |
| MSEL meeting (operations-based) | After scenario timeline stabilizes |
| Final documents approved at FPM | Several weeks before; no big changes after |
| Rehearsal, controller/evaluator training, briefings | Final weeks and days |
| Exercise | Date |
| Hotwash and C/E debrief | Same day |
| Draft AAR/IP | Short window after (many funders set a deadline; ask) |
| After-Action Meeting | After draft review |
| Final AAR/IP and tracking start | After the AAM |

Keep a visible milestone list with owners. Slipping milestones early is the most common cause of a rushed, low-quality exercise.

## 13. Funding and resources

Ask: is there a budget or grant, and what are its rules (allowable costs, food and refreshment limits, reporting)? Typical cost lines: venue, audiovisual, printing, supplies, food, staffing or overtime, contractors or facilitators, actors, props and special effects, transportation, security and medical standby, equipment, translation or accessibility services, evaluation support, and AAR/IP production. Identify **in-kind** resources (people, rooms, equipment, mutual aid, MOUs). If resources are thin, shrink the scope (fewer objectives, more simulation, shorter duration) rather than thin every area. Offer a simple budget table (Sheets type or CSV) when asked.

## 14. Media and public affairs

Decide early whether media are invited, and keep the policy consistent:
- A **press release** (introduction and sponsor, scope and objectives, general scenario information, participating agencies) must not include detail that could hinder objectives.
- A **public announcement** before any exercise in or visible from public space, including suggested alternate routes if congestion is possible.
- **Media policy**: for discussion-based exercises, keep media out of sensitive discussions and avoid filming that stifles candor. Escort media and VIPs; give them a designated area; hold an observer brief and name a public information officer to field questions.
- Exercise-marked messages: all exercise messaging and social media posts clearly identified as exercise to avoid confusion with real events.

## 15. Design completeness check

Before declaring design done, report the status of each (done, draft, TBD, not applicable):

- Purpose and senior leader intent documented
- Scope and extent of play (with assumptions and artificialities)
- 3-5 SMART objectives, capability-aligned, each traced to a scenario thread
- Realistic scenario vetted by SMEs, with ground truth and (if operations-based) MSEL, contingency injects
- Planning team roster with named positions and backups
- Meeting schedule and minutes process; senior leader touchpoints scheduled
- Document set matched to type, with marking, accessibility and distribution
- Evaluation plan: lead evaluator, evaluator roster, EEGs, evaluator training date, data collection methods
- Safety plan: safety controller, real-emergency procedure, weapons/safety policy, halt/cancel process
- Security plan: information handling, site security, clearances if any
- Timeline with milestones, owners and AAR/IP deadline
- Budget and resources identified
- Media and public affairs approach
- Logistics: venue, accessibility, A/V, supplies, registration, parking, escorts
- Briefings scheduled (senior leader, controller/evaluator, actor, player, observer)
- Participant feedback form and hotwash/debrief planned
