# 5 Whys — Reference Guide

## What it is
An iterative interrogation technique that repeatedly asks "Why?" to peel back layers of
symptoms and reach the root cause of a problem. Developed by Sakichi Toyoda; popularized
by the Toyota Production System.

## When to use
- Problem is relatively simple with a discernible causal chain
- Data is limited but knowledgeable people are available
- Need a quick, accessible analysis without heavy tooling
- First-line investigation before deciding if deeper tools are needed

## Step-by-step procedure

### Step 1: Write the problem statement
Write a specific, factual problem statement. It should describe what happened, not why.

> ❌ "The operator made a mistake."
> ✅ "The pump in Line 3 failed and caused a 4-hour production shutdown at 14:23 on [date]."

### Step 2: Ask "Why did this happen?" — Why #1
Record the direct, immediate cause. This is usually the proximate cause — what directly
produced the problem. It is rarely the root cause.

### Step 3: Ask "Why did [Why #1] happen?" — Why #2
Take the answer to Why #1 as your new subject. Ask why that happened.

### Step 4: Continue asking "Why?" — Whys #3–5+
Keep going until one of these stopping conditions is met:
- You reach a cause you can actually fix (root cause)
- You reach a cause outside the organization's control (document and note)
- Further "whys" are speculative without more data (stop and gather data)
- You've gone 7+ levels and causes are still systemic (consider AcciMap or FTA instead)

### Step 5: Validate the causal chain
Read the chain backwards using "therefore" to confirm logical coherence:
> [Root cause] → therefore → [Why N-1] → therefore → ... → [Problem]

If any link doesn't hold logically, the chain has a gap. Fill it or correct it.

### Step 6: Identify corrective actions
For each level of the chain that has an addressable cause, there is a potential corrective
action. Typically, the deepest addressable level gets the primary CA.

---

## Facilitation tips

- **Avoid "human error" as a stopping point.** If Why #N is "the operator forgot" or
  "the technician didn't follow procedure," always ask: Why was it possible for them to forget?
  Why wasn't the procedure followed? What made the error easy to make?
- **Don't lead the witness.** Ask open-ended "why" questions; don't suggest answers.
- **One branch at a time.** If the problem has multiple causal paths, run separate 5 Whys
  for each (or use Fishbone to organize before drilling down).
- **5 is a guideline, not a rule.** Stop when you reach the root cause — could be 3 iterations
  or 7.

---

## Output format

Present the 5 Whys as a numbered chain:

```
Problem: [Statement]

Why 1: [Immediate cause]
Why 2: [Cause of Why 1]
Why 3: [Cause of Why 2]
Why 4: [Cause of Why 3]
Why 5 (Root Cause): [Fundamental underlying cause]

Corrective Action: [Action that addresses the root cause]
```

For multiple parallel branches, present as:

```
Problem: [Statement]

Branch A (Equipment):
  Why 1A → Why 2A → Why 3A → Root Cause A → CA-A

Branch B (Process):
  Why 1B → Why 2B → Root Cause B → CA-B
```

---

## Common pitfalls

| Pitfall | Description | Fix |
|---|---|---|
| Stopping too early | Accepting "human error" as root cause | Keep asking what enabled the error |
| Single-lane thinking | Following only one causal path when there are multiple | Use Fishbone first to identify all branches |
| Speculation | Stating causes as fact without evidence | Mark unverified steps with [unconfirmed] |
| Going circular | Causes loop back to symptoms | Restart; the framing may be off |
| Cause outside scope | Root cause is uncontrollable | Note it; focus CAs on what is controllable |
