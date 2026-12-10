# Step 1 field kit: tune the checklist to the setting and the suspected pathogen

The general checklist is in `steps-1-5.md` (Step 1). Use this file to adapt it. Ask the user three things first: who owns the investigation (civilian health department, military public health, or both), what the suspected disease or syndrome is, and what the setting is (clinic, barracks or dormitory, dining facility, deployed or field site, school, healthcare facility). Then take only the sections that apply. Everything here is a prompt for the user's own authorities and protocols to confirm; where a number or procedure matters (specimen handling, PPE level), take it from the disease's toolkit sheet or case definition on file or from the laboratory, not from this list.

## A. Authority and notification (all settings)

- [ ] Who has the legal authority to investigate here, and has the request been made in writing? (Civilian: the local or state health department. Military: the installation commander through installation public health and preventive medicine. Joint: agree who leads and who is informed.)
- [ ] Reportable? Check `reportable-conditions.md` (Maryland, military, CDC pointer) and make the report now if it is an immediate condition; do not wait for the investigation.
- [ ] Data-sharing: what case-level data may leave the unit or organization, and to whom. Contact and line lists are patient data.
- [ ] A single point of contact for the investigation, and a time for the first update to the person who requested it.

## B. Civilian-led

- [ ] Local health department and state epidemiologist contacts; after-hours numbers.
- [ ] State public health laboratory: which specimens, what container, shipping, and the clinical-material submission rule for this disease (the COMAR table in `reportable-conditions.md` has a column for it).
- [ ] Facility contacts: infection preventionist, medical director, occupational health, food safety or environmental health officer.
- [ ] Ethical review question: is this public health practice (no IRB) or research? Ask the health authority.

## C. Military-led

- [ ] Installation public health or preventive medicine; the medical treatment facility's infection control; the installation commander's staff officer for the response.
- [ ] Reporting route and account: DRSi for Armed Forces Reportable Medical Events (see `reportable-conditions.md`, section 3). The AFRME definitions on file are in `afrme-case-definitions.md`.
- [ ] Higher public health support: the help line printed in the AFRME document (Defense Centers for Public Health, Aberdeen) and the disease's Communicable Disease Toolkit sheet (`communicable-disease-toolkit/`), which lists notification contacts and case-investigation forms.
- [ ] Records: contact tracing records are handled under the Privacy Act system of records the Army toolkit cites; ask public health which rules apply to this unit.
- [ ] Who must be told through the chain of command, and when. For hazards like food, water, or a vendor, the veterinary or food-protection service and the dining facility manager.
- [ ] If civilians and service members are both affected: both reporting routes apply until the authorities say otherwise (see `reporting-checklist.md`).

## D. By suspected pathogen type

Pick the line that fits, then read the disease's toolkit sheet or case definition for specifics.

| Suspected type | Prepare | Sources on file |
|---|---|---|
| Respiratory (measles, pertussis, TB, influenza, COVID-19, meningococcal) | Masks or respirators and fit-testing as the disease requires; negative-pressure or isolation rooms at the receiving facility; immunity and vaccination records of the response team; swabs and viral transport media; a call-ahead plan for patients | `case-definitions/`, `communicable-disease-toolkit/`, `disease-parameters.csv` |
| Enteric, foodborne or waterborne (hepatitis A, norovirus, STEC, shigellosis, botulism) | Stool and food sample containers and cold chain; menus, supplier and delivery records; kitchen and water-system inspection; food-handler exclusion questions; hand-hygiene and cleaning supplies | `foodborne-disease-outbreak.md` and `waterborne-disease-outbreak.md` in `case-definitions/`, toolkit sheets |
| Bloodborne or sexually transmitted (syphilis, hepatitis B or C, HIV) | Privacy-protective interview space; partner-notification plan; sharps and exposure-response plan | `disease-parameters.csv` (syphilis rows) |
| Vector-borne or zoonotic (plague, tularemia, rabies, dengue) | Animal and vector control contacts; exposure-site maps; protective gear for field work | `communicable-disease-toolkit/`, `case-definitions/` |
| Possible bioterrorism or high-consequence agent (anthrax, smallpox, botulism, VHF) | Notify at once through the chain of command and public health; law enforcement coordination; high-level PPE and laboratory-response network contact; do not handle specimens without the lab's instructions | AFRME immediate list, toolkit sheets |
| Unknown or syndrome only | Broad specimen set agreed with the laboratory; a syndromic case definition; early contact with the state laboratory | `steps-1-5.md` Step 2 |

## E. Equipment and records

- [ ] Line-list template and the case-definition rule file (`assets/case-rules-template.csv`).
- [ ] Questionnaire (draft one with `scripts/study_design.py --mode questionnaire` once the disease is known), consent or information sheet if the authority requires one.
- [ ] Laptop or paper with a battery or offline plan; the scripts need only Python (GIS mapping needs extra libraries, see `gis-guide.md`).
- [ ] Specimen kits and the lab's submission forms; coolers and ice packs; labels; chain-of-custody forms.
- [ ] Start the investigation state file: `scripts/investigation_state.py init ...` and record the first decisions with reasons.
