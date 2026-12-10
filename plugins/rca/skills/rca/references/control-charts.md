# Control Charts (Statistical Process Control) — Reference Guide

## What it is
Statistical charts used to monitor process performance over time and distinguish between
two types of variation:
- **Common cause variation**: Natural, random variation inherent to the process (the process
  is stable — "in control")
- **Special cause variation**: Variation due to an identifiable, assignable cause — a signal
  that something specific changed or went wrong

Developed by Walter Shewhart (1924). Central to Statistical Process Control (SPC).

## When to use
- Sequential quantitative data over time is available
- Need to determine if a problem is systemic (always there) or a special event
- Investigating whether a process has drifted or shifted
- Quality improvement and continuous monitoring
- Answers: "Is this variation normal, or is something wrong?"

## Critical distinction: common vs. special cause
The treatment is completely different:
- **Common cause only** → the process itself needs to be redesigned; individual
  adjustments will make things worse ("tampering")
- **Special cause** → investigate the specific event/change that produced the signal;
  remove the assignable cause

---

## Common control chart types

| Chart | Data type | What it monitors |
|---|---|---|
| **X-bar and R chart** | Continuous (subgroups ≥2) | Process mean and range |
| **X-bar and S chart** | Continuous (larger subgroups) | Process mean and std deviation |
| **I-MR chart (Individuals)** | Continuous (single measurements) | Individual values and moving range |
| **p-chart** | Attribute (proportion defective) | Fraction nonconforming |
| **np-chart** | Attribute (count defective, fixed n) | Number nonconforming |
| **c-chart** | Attribute (count of defects, fixed area) | Count of defects |
| **u-chart** | Attribute (count of defects, variable area) | Defects per unit |

**When in doubt for continuous data with single measurements:** Use I-MR.
**When in doubt for defective counts:** Use p-chart.

---

## Control limits vs. specification limits

| Concept | Definition | Source |
|---|---|---|
| **Control limits** (UCL/LCL) | Statistical boundaries based on ±3σ of actual process data | Calculated from data |
| **Specification limits** (USL/LSL) | Customer/design requirements for acceptable product | External requirement |

These are completely different things. A process can be:
- In control AND capable (ideal)
- In control but NOT capable (process is stable but doesn't meet specs — redesign needed)
- Out of control AND capable (special events occur but usually produces acceptable product)
- Out of control AND not capable (worst case)

---

## Reading a control chart: signals of special cause variation

Per Nelson/Western Electric rules, flag any of the following:

| Rule | Signal |
|---|---|
| **1 point beyond ±3σ** | One point outside control limits |
| **2 of 3 beyond ±2σ** | 2 of 3 consecutive points beyond 2σ on same side |
| **4 of 5 beyond ±1σ** | 4 of 5 consecutive points beyond 1σ on same side |
| **8 in a row same side** | 8 consecutive points on same side of centerline (run) |
| **6 in a row trending** | 6 consecutive points continuously increasing or decreasing |
| **14 alternating** | 14 consecutive points alternating up/down |

Fewer rules = fewer false alarms. For most RCA purposes, rules 1 and the run rules (8 in a row) are most important.

---

## Step-by-step procedure for RCA

### Step 1: Confirm data requirements
- Is the data sequential/time-ordered? (Required)
- Is the measurement consistent (same unit, same instrument, same method)?
- How many data points? (Minimum ~20-25 for initial chart; more is better)

### Step 2: Choose the right chart type
Based on data type (continuous vs. attribute) and subgroup size.

### Step 3: Calculate control limits
For I-MR chart (most common for RCA):
- Centerline (CL) = mean of all individual values (X̄)
- Moving ranges = |X_i - X_{i-1}|
- Mean moving range (MR̄)
- UCL_X = X̄ + 2.66 × MR̄
- LCL_X = X̄ - 2.66 × MR̄
- UCL_MR = 3.267 × MR̄

### Step 4: Plot the chart and apply signal rules
Plot each data point in time order. Mark control limits. Apply the signal rules above.

### Step 5: Interpret
- **No signals** → process is in statistical control; variation is common cause
  → Root cause analysis of individual events is unlikely to be productive
  → Focus on process redesign
- **Signals present** → special causes exist at those points/periods
  → Investigate those specific times: what was different? (leads to Change Analysis or 5 Whys)

### Step 6: Stratify if needed
If the chart is noisy or signals are unclear, stratify data by shift, machine, operator,
or material lot — separate charts for each subgroup often reveal the source.

---

## Output format (text representation)

```
Process: [What is being measured]
Metric: [Unit of measurement]
Period: [Date range, N = number of observations]

Chart Type: I-MR

Statistical Summary:
  Mean (X̄): [value]
  UCL: [value]
  LCL: [value]
  MR̄: [value]

Signals detected:
  - [Date/point #]: Point beyond 3σ — value = [X], UCL = [X]
  - [Dates]: 8 consecutive points above centerline (dates: ...)

Interpretation: [In control / Out of control at these points]

Next steps: [Investigate signal points using Change Analysis / 5 Whys]
```

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Treating all variation as special cause | Apply signal rules; not every outlier is significant |
| Using specification limits instead of control limits | Calculate limits from actual data |
| Recalculating limits every time a point is added | Establish baseline limits from stable period; update periodically |
| Not stratifying when chart is noisy | Break data into subgroups (shift, machine, operator) |
| Investigating common cause variation | Common cause → process redesign, not incident investigation |
