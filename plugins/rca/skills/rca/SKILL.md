---
name: rca
description: >
  Conduct structured Root Cause Analysis (RCA) for any type of problem, incident, failure,
  defect, or adverse event. This skill intelligently assesses the nature and character of
  the problem, selects the most appropriate analytical tool(s) from a comprehensive toolkit,
  and guides the user step-by-step through the analysis to identify true root causes and
  corrective actions.

  Use this skill whenever the user describes: a failure, incident, accident, defect, or adverse
  event they want to investigate; recurring problems they can't seem to fix; safety incidents
  or near-misses; quality escapes or process breakdowns; system outages or software failures;
  organizational or operational failures; or any situation where the user asks "why did this
  happen?" or "how do we prevent this from happening again?" Also trigger for explicitly named
  RCA methods (5 Whys, Fishbone, FMEA, Fault Tree, etc.), risk assessment requests, and
  proactive failure analysis before something goes wrong.
---

# Root Cause Analysis (RCA) Skill

RCA is not a single technique — it is a toolbox. The most important step is choosing the right
tool (or combination of tools) for the specific character of the problem. This skill guides that
selection and then walks through the analysis collaboratively.

---

## Phase 1: Problem Intake and Characterization

Before selecting any tool, understand the problem thoroughly. Ask the user for the following
information if it isn't already provided. Don't barrage them with all questions at once — work
conversationally, with follow-up questions as needed:

### Core intake questions

1. **What happened?** Get a plain-language description of the problem, failure, or event.
   - When did it occur? (single event, recurring, trending?)
   - Where did it occur? (which system, process, location, team?)
   - What was the impact? (safety, quality, cost, time, regulatory, reputational?)

2. **What is the domain?** This shapes the right vocabulary and tool choice.
   - Industrial/manufacturing, healthcare/clinical, software/IT, military/defense,
     aviation/aerospace, organizational/management, environmental, research, other?

3. **What triggered this analysis?**
   - Reactive: After an incident or failure has already occurred
   - Proactive: Before a failure — risk assessment, design review, process change
   - Ongoing: Recurring problem or trend

4. **What do you already know?**
   - Are there hypotheses about causes already?
   - What data is available? (logs, records, measurements, witness accounts, timelines)
   - Have there been prior investigations into this or similar problems?

5. **What is the scope?**
   - Single component/step failure vs. system-level vs. organizational/sociotechnical
   - Did multiple defenses, barriers, or layers fail, or just one?
   - Were human factors involved (decisions, actions, omissions)?

6. **What is the goal of this analysis?**
   - Prevent recurrence (corrective actions)
   - Meet regulatory or reporting requirements
   - Prioritize which problems to fix first
   - Improve a process or design proactively
   - Document and communicate findings

---

## Phase 2: Tool Selection

After intake, assess the problem against the selection criteria below and choose the most
appropriate tool(s). Read `references/selection-guide.md` for the detailed decision matrix.

### Quick selection heuristics

| Problem character | Primary tool(s) |
|---|---|
| Simple, linear causal chain | 5 Whys |
| Multiple cause categories, brainstorming | Fishbone/Ishikawa |
| Unknown cause, need to discriminate IS vs. IS NOT | Kepner-Tregoe |
| Something recently changed | Change Analysis |
| Complex technical system, logical decomposition | Fault Tree Analysis |
| Proactive risk assessment before failure | FMEA |
| Multiple recurring defects, need to prioritize | Pareto Analysis |
| Safety incident, multiple layered failures | Swiss Cheese Model |
| What barriers/defenses failed? | Barrier Analysis |
| Statistical process data, variation analysis | Control Charts |
| Bidirectional risk: threats AND consequences | Bowtie Analysis |
| Complex accident, organizational/sociotechnical | AcciMap |

### Combination patterns (common in practice)

- **5 Whys + Fishbone**: Use Fishbone to brainstorm categories, then run 5 Whys down each branch
- **Change Analysis → 5 Whys**: Identify what changed, then drill into why
- **Pareto → 5 Whys/Fishbone**: Prioritize top contributors, then analyze each
- **Swiss Cheese → Barrier Analysis**: Map the holes, then systematically analyze each failed barrier
- **FMEA → Bowtie**: Use FMEA to identify failure modes, Bowtie to map controls for top risks
- **FTA → AcciMap**: Technical tree feeds into sociotechnical systemic map
- **Kepner-Tregoe → Fishbone**: Use KT to isolate the true cause, Fishbone to explore contributing factors

---

## Phase 3: Conduct the Analysis

Once the tool(s) are selected, read the corresponding reference file(s) from `references/`
and walk the user through the analysis step by step. Reference files:

- `references/5-whys.md`
- `references/fishbone.md`
- `references/kepner-tregoe.md`
- `references/change-analysis.md`
- `references/fault-tree.md`
- `references/fmea.md`
- `references/pareto.md`
- `references/swiss-cheese.md`
- `references/barrier-analysis.md`
- `references/control-charts.md`
- `references/bowtie.md`
- `references/accimap.md`

### Conducting the analysis: general principles

- **Work collaboratively.** Don't fill in answers — ask the user and build the analysis from
  their domain knowledge. Your job is to structure, prompt, and synthesize.
- **Be skeptical of first answers.** When someone says "the operator made an error," that is
  almost never the root cause. Keep asking what enabled, allowed, or caused that error.
- **Distinguish contributing factors from root causes.** A root cause is something that, if
  corrected, would prevent recurrence. A contributing factor makes recurrence more likely but
  is not the single point of failure.
- **Stay in scope.** Don't let the analysis expand infinitely. When causes start falling outside
  the team's control or the investigation's scope, note them and move on.
- **Verify with evidence.** For each proposed root cause, ask: "What evidence supports this?
  What evidence could disprove it?" Don't accept speculation as conclusion.

---

## Phase 4: Synthesize Findings

After completing the analysis, produce a structured summary. Always include:

### RCA Summary Report Template

```
## RCA Summary

**Problem Statement:** [One sentence, specific and measurable]
**Event Date/Timeframe:** [When]
**Domain/System:** [What system or process was involved]
**Analysis Method(s) Used:** [Which tools]

---

### Timeline of Events (if applicable)
[Key events in chronological order]

### Immediate Cause(s)
[What directly caused the problem — the "what"]

### Contributing Factors
[Conditions that enabled or worsened the problem — the "how"]

### Root Cause(s)
[The deepest underlying cause(s) — the "why". Label each as:
  Systemic root cause, Human factors root cause, Technical root cause, etc.]

### Evidence Supporting Root Cause(s)
[What data, observations, or records support each conclusion]

### Corrective Actions (CAs)
| Action | Addresses | Owner | Priority | Due Date |
|--------|-----------|-------|----------|----------|
| [Action 1] | [Root cause or contributing factor] | | High/Med/Low | |

### Preventive Actions (PAs)
[Actions that prevent similar failures in other areas/systems]

### Residual Risk
[What risks remain after planned actions are implemented]

### Lessons Learned
[Generalizable insights beyond this specific event]
```

---

## Phase 5: Corrective Action Guidance

After identifying root causes, help the user develop corrective actions that are:

- **Targeted**: Each CA addresses a specific root cause or contributing factor
- **Measurable**: Success can be verified (not vague "improve training")
- **Feasible**: Within the team's authority and resources
- **Preventive**: Eliminates the root cause, not just the symptom
- **Timely**: Assigned to a specific owner with a deadline

### CA hierarchy (prefer higher-order fixes)
1. **Elimination** — remove the hazard/failure mode entirely
2. **Substitution** — replace with something safer or more reliable
3. **Engineering controls** — design out the failure path
4. **Administrative controls** — procedures, training, policies
5. **Detection controls** — inspection, monitoring, alarms
6. **Personal protective measures** — last resort (least effective)

---

## Caveats and quality checks

Before finalizing any RCA, verify:
- [ ] The problem statement is specific and measurable
- [ ] The analysis was not stopped at "human error" without asking what caused the error
- [ ] Each root cause is supported by evidence, not just plausible speculation
- [ ] At least one corrective action directly addresses each identified root cause
- [ ] The analysis considered both technical and human/organizational factors
- [ ] Findings are stated at the right level of specificity — not so general as to be useless,
      not so narrow as to miss the systemic issue

---

## Visual outputs

Where appropriate, offer to generate visual representations of the analysis:
- Fishbone diagrams → Mermaid flowchart or SVG
- Fault trees → Mermaid flowchart with AND/OR notation
- 5 Whys chains → simple cascading diagram
- Swiss Cheese layers → layered SVG illustration
- Bowtie → symmetrical diagram with threat/barrier/consequence labels
- Pareto → bar chart with cumulative line

Ask the user if they'd like a diagram before generating one.
