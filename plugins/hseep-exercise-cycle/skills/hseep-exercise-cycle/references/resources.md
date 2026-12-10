# Resources and where to get them

Read this when the user wants official templates, doctrine, courses or examples, or asks "is there a FEMA form for this?"

## What this skill was and was not able to collect

The requested starting point is the FEMA PrepToolkit HSEEP Resources page: `https://preptoolkit.fema.gov/web/hseep-resources`. Automated access to that page and to fema.gov was refused (robots policy and bot detection), so the page itself could not be browsed and **no official template files were downloaded**. Instead:

- The **2020 HSEEP doctrine text** was read from a state-hosted copy and drives the reference files here.
- The **template and course list** below was assembled from state and federal pages that mirror or link to FEMA's resources (listed under "Where each item was seen").
- The user later supplied three **official templates** (AAR/IP, EEG, MSEL), now bundled in `assets/fema-official/`; see `references/official-templates.md`.
- The remaining `assets/` files are **original starter structures** aligned to the official ones, not copies of FEMA's files.

For any other FEMA template, ask the user to download the current version from the PrepToolkit page and share it; then fill it directly. Also tell the user the PrepToolkit may require a free account for some features and that its contents change.

## Core doctrine and guidance (verify currency)

| Item | Link | Note |
|---|---|---|
| HSEEP landing page | https://www.fema.gov/hseep | FEMA's main page: doctrine, information sheet, FAQ, webinars |
| HSEEP Doctrine, January 2020 (supersedes 2013) | https://www.fema.gov/sites/default/files/2020-04/Homeland-Security-Exercise-and-Evaluation-Program-Doctrine-2020-Revision-2-2-25.pdf | Primary source. A state-hosted copy: https://dem.utah.gov/wp-content/uploads/sites/18/2020/02/HSEEP-2020-final.pdf |
| HSEEP 2020 Information Sheet | https://www.fema.gov/sites/default/files/2020-04/HSEEP-Information-Sheet-20200203.pdf | What changed in 2020 |
| HSEEP 2020 FAQ | https://dem.utah.gov/wp-content/uploads/sites/18/2020/02/HSEEP-Frequently-Asked-Questions-2020-FAQ01-20200204.pdf | Includes "what is HSEEP compliant?" |
| PrepToolkit HSEEP resources | https://preptoolkit.fema.gov/web/hseep-resources | Templates and tools (not browsable by this skill) |
| FEMA planning and exercises tools page | https://www.fema.gov/emergency-managers/planning-exercises/tools | PrepToolkit registration, best-practice guidance, HSEEP video series |
| Core Capability Development Sheets | https://www.fema.gov/core-capability-development-sheets | Capability targets and critical tasks to adapt for objectives and EEGs |
| National Preparedness Goal | https://www.fema.gov/national-preparedness-goal | Defines the core capabilities used for objective alignment |

## Templates (as listed on state and federal mirror pages)

Seen as HSEEP templates on public preparedness pages; the official versions live in PrepToolkit. The "Starter in this skill" column points to our original structure where one exists.

| Template | Format | Starter in this skill |
|---|---|---|
| Situation Manual (SitMan) | Word | Outline in `design-development.md` section 7 |
| Master Scenario Events List (MSEL) | Spreadsheet | Official file bundled; working copy `assets/msel-template.csv` |
| Exercise Evaluation Guide (EEG) | Word | Official file bundled; working draft `assets/eeg-template.md` |
| Discussion-based player handout ("placemat") | Word | Offer to draft from objectives and key issues |
| Weapons and safety policy | Word | Offer to draft; must be coordinated with legal and safety offices |
| Participant feedback form | Word | Offer to draft from the evaluation reference |
| After-Action Report / Improvement Plan (AAR/IP) | Word | Official file bundled; working draft `assets/aar-ip-template.md`, `assets/corrective-action-tracker.csv` |
| Planning meeting agendas, briefings and minutes | Word/PowerPoint | `assets/planning-meeting-agendas.md` |
| Controller/Evaluator briefing and debrief decks, actor brief | PowerPoint | Briefing outlines in `conduct.md` |
| Sign-in sheet, name tents, table tents, symptomology cards, badges | Word | Offer to draft |
| Exercise starter kits (aligned to National Exercise Program priorities) | Mixed | Mentioned on state pages; check PrepToolkit and FEMA |
| Integrated Preparedness Plan (IPP) and IPPW guide | Word | Described in doctrine chapter 2 |

## Training and courses

| Course | Level | Note |
|---|---|---|
| IS-120.C An Introduction to Exercises | Free online (FEMA EMI) | Best first stop for new planners |
| IS-130.A How to be an Exercise Evaluator | Free online (FEMA EMI) | Use to train evaluators (pearl 5) |
| E/K/L0146 HSEEP Course | Classroom/virtual, about 16 hours | Student manual (January 2022): https://des.mt.gov/Preparedness/EKL0146-SM-January-2022-Final.pdf. Program page: https://training.fema.gov/programs/hseep/ |
| Master Exercise Practitioner Program (MEPP) | Advanced | https://training.fema.gov/mepp/ |
| FEMA HSEEP training videos | Short videos | Overview of design, conduct and evaluation topics (FEMA National Exercise Division) |
| FEMA best-practice guidance on virtual and safe exercises | Guidance | Virtual exercise delivery; safety, inclusion, accessibility. Find via the FEMA tools page |

Course URLs for IS-120.C and IS-130.A were not individually verified; search "FEMA EMI IS-120.C" and "IS-130.A" on training.fema.gov.

## Sector-specific and example sources

| Source | Why it helps |
|---|---|
| ASPR TRACIE exercise topic collection: https://asprtracie.hhs.gov/technical-resources/7/exercise-program/6 | Healthcare and public health exercise templates, hospital drills, AAR/IP examples, evaluation toolkits |
| CDPHE Exercise development resources: https://cdphe.colorado.gov/dcphr/epr/exercise-development-resources | One-page list of HSEEP templates and courses; ESF-8 partners |
| Utah DEM exercises page: https://dem.utah.gov/exercises | State-adapted templates (Exercise Plan, Overview, AAR, IP, Executive Summary) and HSEEP graphics |
| Illinois IEMA-OHS HSEEP documents: https://iemaohs.illinois.gov/training/hseep.html | Controller/evaluator and actor brief presentations |
| Arkansas ADEM exercise resources: https://dps.arkansas.gov/emergency-management/adem/training-exercise/exercise/exercise-resources/ | Exercise workbook, master task list, planning timeline, improvement plan matrix, sign-in sheet |
| University of Rochester HSEEP page: https://urmc.rochester.edu/emergency-preparedness/Preparedness-and-Response-Tools-Resources/Homeland-Security-Exercise-and-Evaluation-Program | Participant feedback form, observer and player briefings, TTX briefing, EEG instructions |
| California EPO pre-exercise templates: https://www.cdph.ca.gov/Programs/EPO/Pages/swmhe_pre-exercise_templates.aspx | Planning milestone list, controller/evaluator briefing deck, save-the-date flyer |

Treat state versions as examples: they add local instructions. When the user has an agency or funder, ask which version the funder accepts.

## Using these in a session

- If the user asks for "the FEMA template", say what the official template is, give the link, and offer an editable starter from `assets/` so work is not blocked.
- If the user pastes or attaches a FEMA template, work in it directly and keep its structure.
- Do not claim a document is "HSEEP-compliant" on the basis of using a template. The FAQ notes compliance means conforming to the fundamental principles and methodology; offer a short check against the principles in `SKILL.md`.
