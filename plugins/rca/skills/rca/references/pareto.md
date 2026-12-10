# Pareto Analysis — Reference Guide

## What it is
A prioritization technique based on the Pareto Principle (80/20 rule) — the observation that
roughly 80% of effects come from 20% of causes. In quality management, a small number of
defect types or failure modes typically account for the vast majority of total defects/failures.
Pareto Analysis identifies which problems to fix first for maximum impact.

Named for economist Vilfredo Pareto; popularized by Joseph Juran for quality management.

## When to use
- Multiple different types of defects, failures, or problems exist
- Quantitative frequency or impact data is available
- Need to prioritize which root causes to investigate first
- Recurring problems where effort should be focused strategically
- Answers the question "where should we focus?" before answering "why is this happening?"

## What it does NOT do
Pareto Analysis identifies WHAT is most important, not WHY it happens. It is always followed
by a root cause tool (5 Whys, Fishbone, etc.) for the top-priority items.

---

## Step-by-step procedure

### Step 1: Define the categories
Identify the discrete categories to analyze. Common choices:
- Type of defect (cracked, missing, wrong dimension, wrong label...)
- Step in the process where failure occurs
- Product line, machine, shift, operator team
- Type of complaint or incident
- Root cause category (if already known)

The categories should be mutually exclusive and collectively exhaustive (MECE).

### Step 2: Collect data
Gather counts, frequencies, costs, or other impact metrics for each category.
- Use a check sheet or tally chart during a defined observation period
- Pull from defect logs, incident reports, complaint databases, service records

### Step 3: Sort and calculate cumulative percentage
Sort categories from most frequent (or highest impact) to least:

```
Category      | Count | % of Total | Cumulative %
Type A        | 145   | 42.0%      | 42.0%
Type B        | 87    | 25.2%      | 67.2%
Type C        | 54    | 15.6%      | 82.8%
Type D        | 33    | 9.6%       | 92.4%
Type E        | 18    | 5.2%       | 97.6%
Other         | 8     | 2.4%       | 100.0%
TOTAL         | 345   | 100%       |
```

### Step 4: Identify the "vital few"
Draw the 80% cumulative line. Categories left of this line are the "vital few" — the ones
responsible for ~80% of the problem. In the example above: Types A, B, and C.

Note: The 80/20 split is a guideline, not a law. The practical question is: "Which few
categories account for most of the impact, and are they actionable?"

### Step 5: Prioritize investigation
Focus root cause analysis (5 Whys, Fishbone, etc.) on the top 2-4 categories.
Fixing the top category typically has the highest ROI.

### Step 6: Repeat after corrective actions (stratified Pareto)
After implementing CAs for the top categories, run a new Pareto to confirm reduction and
identify what is now the top issue. This is the core of continuous improvement.

---

## Stratification: cutting the data differently
If the initial Pareto is inconclusive, stratify the data by another dimension to reveal
hidden patterns:
- Same defect type, but by time of day, shift, or day of week
- Same defect type, but by machine or production line
- Same incident type, but by department or unit

Stratification often reveals that a "widespread" problem is actually concentrated in a
specific context.

---

## Output format

```
Pareto Analysis: [Topic]
Time Period: [Date range]
Total events: [N]

Sorted Data:
| Rank | Category | Count | % | Cumulative % |
|---|---|---|---|---|
| 1 | [Top item] | [N] | [%] | [%] |
...

Vital Few (accounts for ~80%): [Category A, Category B, ...]

Recommended next steps:
1. Conduct RCA (5 Whys/Fishbone) for [Category A]
2. Conduct RCA for [Category B]
3. Collect additional stratified data on [Category] by [dimension]
```

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Using frequency when cost matters more | If some defects cost 10x more, use cost-weighted Pareto, not count-based |
| Categories too broad | Refine categories so each maps to a distinct cause or process step |
| Only running once | Repeat after CAs to confirm improvement |
| Not stratifying | If the top category is still vague, cut the data by shift, machine, or team |
| Stopping at the Pareto | Always follow up with a root cause tool for the vital few |
