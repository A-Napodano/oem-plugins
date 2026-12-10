# Official FEMA templates: structure and how to fill them

Read this only when the user explicitly asks for the official FEMA AAR/IP or EEG as a Word file (or says a funder requires the official template). Do not build Word documents otherwise; default to Markdown and CSV. The three files below are the FEMA HSEEP 2020 templates (Rev. 2020 508), supplied by the user from the FEMA site and bundled in `assets/fema-official/`.

| File | Use |
|---|---|
| `AAR-IP_HSEEP_Template_2020_508.docx` | After-Action Report / Improvement Plan |
| `EEG_Blank_HSEEP_Template_2020_508.docx` | Exercise Evaluation Guide |
| `MSEL_HSEEP_Template_2020_508.xls` | Master Scenario Events List (opens in Excel or LibreOffice; reading it from code needs LibreOffice to convert it first) |

If the user has a newer FEMA download, prefer theirs and re-check the script against it (`fema_docx.py placeholders their.docx`).

## Workflow

0. Confirm the user wants the Word file; if not, stop at the Markdown draft.
1. Draft the content with the user in Markdown (`assets/aar-ip-template.md`, `assets/eeg-template.md`).
2. Convert to the JSON spec below.
3. Run `python3 scripts/fema_docx.py aar spec.json out.docx` (or `eeg`). The script fills the official file in place, keeps its styles, section breaks, landscape Improvement Plan and headers/footers, and prints any placeholder still left.
4. Render to PDF (`soffice --headless --convert-to pdf`) and look at it before delivering.
5. Tell the user what remains unfilled (often the protective marking; never invent one).

The script fills yellow-highlighted placeholders and removes the highlight. It needs `python-docx`. Commands: `aar spec.json out.docx`, `eeg spec.json out.docx` (add `--template path.docx` to use a different copy of the official file), `unfilled file.docx` (placeholders still left), `placeholders template.docx` (every placeholder in a template).

## What the official templates add to doctrine

- **Rating scale: P / S / M / U** (Performed without Challenges, with Some Challenges, with Major Challenges, Unable to be Performed). The EEG rates each **Organizational Capability Target**, then gives a **Final Capability Rating**. The AAR summary table rates each objective-capability pair. Use this scale unless the funder specifies another. The full definitions are in the Word files.
- **AAR areas for improvement state the problem only.** Each has an observation statement, a Reference (plans, policies, procedures, regulations, laws) and an Analysis (root cause). The template says explicitly not to put recommendations or corrective actions there; those go in the Improvement Plan.
- **Strengths** are introduced with "The [full or partial] capability level can be attributed to the following strengths."
- **Improvement Plan columns**: Capability; Issue/Area for Improvement; Corrective Action; Capability Element; Primary Responsible Organization; Organization POC; Start Date; Completion Date. It sits in a landscape appendix (Appendix A).
- **Appendix B** lists participants grouped Federal, State, and each jurisdiction.
- **Protective marking and sponsor** go in every header/footer. Ask the user for the marking; do not choose one.
- **EEG structure**: focus area banner; objective; capability; 1-3 Organizational Capability Targets each with several Critical Tasks and Source(s); rating chart (target, tasks, observation notes and explanation of rating, target rating); final capability rating; evaluator name, email, phone; ratings key and definitions.
- **MSEL columns** (official order): Event, Date, Time, Category, Inject Mode, Synopsis (20 words or less), From, To, Message, Expected Action, Responsible Organization, POC/Author, Comment. **Category** values: ExPA (expected player action), Inject, Contingency Inject, Other. **Inject Mode** values: In Person, Fax, Phone, Electronic Mail. The official template refers to a "Numbering Guide" that is not in the file; use a consistent alphanumeric scheme. (The official dropdown spells "Contingency" incorrectly; use the correct spelling.)

`assets/msel-template.csv` keeps those 13 columns unchanged and adds three to the right: Exercise Objective, Capability / Critical Task, and Actual Time Delivered / Observed. The additions give objective traceability (pearl 3) and the actual-time log doctrine asks controllers to keep. `assets/msel-field-guide.md` holds FEMA's field definitions. The MSEL stays a CSV; if the user separately wants the official Excel MSEL, the bundled .xls is the file to hand over.

## AAR/IP JSON spec

```json
{
  "exercise_name": "Formal exercise name (also shown in headers; keep it short, see Known limits)",
  "date": "Report date for the cover",
  "exercise_date": "Date of the exercise, for the IP closing line",
  "sponsor": "Sponsor organization (header/footer)",
  "marking": "Protective marking, if the user supplied one",
  "ip_org": "Organization or jurisdiction the IP is for",
  "overview": {
    "dates": "...",
    "scope": ["exercise type", "duration", "location", "exercise parameters"],
    "focus_areas": "Response",
    "capabilities": ["line 1", "line 2"],
    "objectives": ["Objective 1: ...", "Objective 2: ..."],
    "threat_hazard": "...",
    "scenario": "2-3 sentences",
    "sponsor": "...",
    "participants": "summary count and level",
    "poc": "name, title, agency, phone, email"
  },
  "objectives": [
    {"name": "Objective 1: ...",
     "capabilities": [
       {"name": "Capability", "rating": "P|S|M|U", "level": "full|partial",
        "strengths": ["..."],
        "areas_for_improvement": [
          {"statement": "problem only, no recommendation",
           "reference": "plan section", "analysis": "root cause and impact"}]}]}
  ],
  "improvement_plan": [
    {"capability": "Capability 1: name", "issue": "1. area for improvement",
     "action": "SMART corrective action", "element": "Planning",
     "org": "...", "poc": "role", "start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}
  ],
  "participants": {"Federal": ["..."], "State": ["..."], "Jurisdiction A": ["..."]}
}
```

Notes: an empty `strengths` or `areas_for_improvement` list produces an explicit "none" sentence. The overview `scope` list fills the four blanks of the scope sentence. Put multiple lines in a cell by passing a list.

## EEG JSON spec

```json
{
  "exercise_name": "...", "exercise_date": "...", "organization": "...",
  "venue": "...", "sponsor": "...", "marking": "optional", "eeg_id": "01",
  "focus_area": "Response",
  "capability": "Capability name",
  "objective": "SMART objective",
  "targets": [
    {"target": "customized capability target (critical task + impact + timeframe)",
     "tasks": ["critical task", "critical task"],
     "sources": "plan, policy or SOP with section",
     "notes": "leave empty for a blank EEG; evaluators complete during play",
     "rating": "P|S|M|U"}
  ],
  "final_rating": "P|S|M|U",
  "evaluator": {"name": "...", "email": "...", "phone": "..."}
}
```

For a **blank EEG to hand to evaluators**, supply targets and tasks and leave `notes`, `rating`, `final_rating` and the evaluator block for them. The script currently requires a rating value; pass `"P"` and tell evaluators to overwrite, or fill after play. (If you need truly empty rating cells, edit the output with python-docx after the build.)

Make one EEG per capability. Make as many as the exercise has capabilities; confirm with the user whether the funder expects one per objective or per capability.

## Known limits

- Long exercise or organization names get clipped on the right side of the header/footer on **portrait pages** of the EEG (the template's tab stops). Keep the name short or shorten it in the header only and tell the user.
- The Improvement Plan table is narrow; long corrective actions wrap heavily. Keep each action tight and put detail in the working tracker.
- The script does not compute ratings; the evaluation team decides them using the official definitions.
- It fills only the structure the 2020 templates have. If FEMA revises the templates, run `placeholders` against the new file and adjust.
