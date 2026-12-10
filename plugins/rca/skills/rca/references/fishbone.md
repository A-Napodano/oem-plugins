# Fishbone / Ishikawa Diagram — Reference Guide

## What it is
A cause-and-effect diagram shaped like a fish skeleton: the "head" is the problem (effect),
and the "bones" are categories of potential causes. Developed by Kaoru Ishikawa (1960s).
Also called the Cause-and-Effect Diagram or C&E Diagram.

## When to use
- Multiple potential causes need to be organized and explored
- Team-based brainstorming is needed
- Want to ensure no category of cause is overlooked
- Often used before 5 Whys to identify which branch(es) to drill into

---

## Step-by-step procedure

### Step 1: Define and write the effect (problem statement)
Place the specific, factual problem statement at the right ("the head").

### Step 2: Draw the spine and choose your cause categories
Draw a horizontal arrow pointing to the problem. Select the framework appropriate for the
domain (see below). Draw diagonal "bones" off the spine for each category.

**Framework selection:**

| Framework | Best for | Categories |
|---|---|---|
| **6Ms** | Manufacturing, industrial | Man, Machine, Method, Material, Measurement, Mother Nature (Environment) |
| **8Ps** | Service, healthcare, business | People, Process, Policy, Place, Procedure, Product, Plant/Equipment, Promotion |
| **4Ss** | Service processes | Surroundings, Suppliers, Systems, Skills |
| **PEME** | General-purpose | People, Equipment, Methods, Environment |
| **Custom** | Any domain | Define categories specific to the problem space |

### Step 3: Brainstorm causes within each category
For each bone/category, ask: "How could [this category] cause or contribute to [the problem]?"
- Write potential causes as sub-branches off the main bone
- Don't evaluate or dismiss during brainstorming — capture everything
- Ask "why?" for each cause to add sub-sub-branches (depth = detail)

### Step 4: Analyze and prioritize
Once brainstorming is complete:
- Identify causes that appear in multiple categories (convergence signal)
- Circle or highlight causes supported by evidence or data
- Mark causes that are speculative (need investigation)
- Mark causes that are within scope to address

### Step 5: Select causes for deeper investigation
Choose the 2-4 most likely/impactful causes to investigate further. These become the
inputs to a 5 Whys analysis, Kepner-Tregoe, or data collection.

---

## Facilitation tips

- **Separate brainstorming from evaluation.** Don't dismiss any idea during generation.
- **Use the silent brainstorm technique** for groups: each person writes causes on sticky
  notes first, then shares — prevents groupthink.
- **Depth matters.** A flat list of first-level causes is less useful than a diagram with
  2-3 levels of "why" within each category. Push for depth on the most promising branches.
- **Look for cross-category causes.** A cause that appears across multiple categories
  (e.g., "lack of training" shows up under People, Method, AND Policy) is a strong signal
  it's a significant contributor.

---

## Output format

Present textually as:

```
Problem (Effect): [Statement]

CATEGORY: [Name]
  └─ Cause 1
       └─ Sub-cause 1a
       └─ Sub-cause 1b
  └─ Cause 2

CATEGORY: [Name]
  └─ Cause 3
  └─ Cause 4
       └─ Sub-cause 4a

[...repeat for all categories...]

Priority causes for investigation:
1. [Cause] — supported by [evidence]
2. [Cause] — high-likelihood, needs data
3. [Cause] — appeared across multiple categories
```

---

## Common pitfalls

| Pitfall | Fix |
|---|---|
| Staying at surface level | Push depth: ask "why?" within each branch |
| Treating it as the final answer | Fishbone generates hypotheses; still need verification |
| Wrong framework for domain | Match category framework to the domain (6Ms ≠ 8Ps) |
| Omitting organizational/management causes | Explicitly prompt: "Are there any policy, management, or cultural causes?" |
| Diagram too crowded | For complex problems, run separate Fishbones for each major sub-system |
