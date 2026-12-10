# RCA Tool Selection Guide

This reference contains the detailed decision matrix for selecting the right RCA tool(s).
Read this during Phase 2 when assessing a problem.

---

## Decision Dimensions

Assess the problem across these six dimensions, then use the matrix below.

### 1. Analysis Intent
- **Reactive** — An event has already occurred; goal is prevent recurrence
- **Proactive** — No failure yet; goal is to identify and mitigate risks before they occur
- **Improvement** — Ongoing process or recurring defect; goal is systematic improvement

### 2. Problem Complexity
- **Simple** — One or two causal steps, obvious domain, limited contributors
- **Moderate** — Multiple causal pathways, some uncertainty about cause
- **Complex** — Many interacting factors, multiple systems/teams, organizational elements

### 3. System Type
- **Technical** — Mechanical, electrical, software, chemical, structural
- **Human** — Behavioral, cognitive, skills-based errors, violations
- **Organizational** — Management, policy, culture, communication, resource allocation
- **Sociotechnical** — Interaction of technical systems with human and organizational factors

### 4. Data Availability
- **Rich** — Quantitative data, logs, measurements, statistical records available
- **Moderate** — Some records, interviews, partial data
- **Limited** — Mainly anecdotal, single event, few records

### 5. Temporal Pattern
- **One-time event** — Happened once, circumstances may not recur
- **Recurring** — Same or similar failure has happened multiple times
- **Trending** — Gradual drift or change over time

### 6. Scope
- **Narrow** — Single component, step, or operator
- **System** — Multiple components or process steps interacting
- **Organizational/Systemic** — Spans teams, departments, management levels

---

## Tool Selection Matrix

### 5 Whys
**Best for:** Simple to moderate problems with a fairly linear causal chain  
**Requires:** A reasonably clear starting failure and access to people who know the process  
**Strengths:** Fast, accessible to all skill levels, reveals proximate and root causes  
**Limitations:** Can stop too early; multiple causal paths are hard to manage; not suitable for complex systemic failures  
**Use when:**
- Complexity: Simple → Moderate
- Data: Limited → Moderate
- Pattern: Any
- Scope: Narrow → System

### Fishbone / Ishikawa Diagram
**Best for:** Brainstorming and organizing multiple potential causes across categories  
**Requires:** Group of people with domain knowledge  
**Strengths:** Structured brainstorming; prevents tunnel vision; good for team-based investigation  
**Limitations:** Shows correlation, not causation; can generate many branches without prioritizing  
**Use when:**
- Causes are unknown or numerous
- Team brainstorming needed
- Want to rule out causes systematically
- Complexity: Moderate
- Scope: Narrow → System

**Standard cause categories (select the right framework for the domain):**
- **6Ms (Manufacturing):** Man, Machine, Method, Material, Measurement, Mother Nature (Environment)
- **8Ps (Service/Healthcare):** People, Process, Policy, Place, Procedure, Product, Price, Promotion
- **4Ss (Service):** Surroundings, Suppliers, Systems, Skills
- **PEME (General):** People, Equipment, Methods, Environment

### Kepner-Tregoe (KT) Problem Analysis
**Best for:** Problems where the cause is genuinely unknown and multiple hypotheses exist  
**Requires:** Good factual information about what IS and IS NOT affected  
**Strengths:** Highly rigorous; forces discrimination between competing hypotheses; evidence-based  
**Limitations:** Time-intensive; requires disciplined data gathering  
**Use when:**
- Cause is truly unknown
- Multiple competing hypotheses need to be discriminated
- Someone says "we have no idea why this is happening"
- Complexity: Moderate → Complex
- Data: Moderate → Rich

### Change Analysis
**Best for:** Problems that began after something changed  
**Requires:** Ability to define a reference state ("before") and compare to current state  
**Strengths:** Fast and intuitive; narrows the search space dramatically  
**Limitations:** Only useful when a change preceded the problem; doesn't work for gradual drift without data  
**Use when:**
- The problem started at a specific point in time
- A change (software update, new supplier, staff change, procedure revision) preceded the problem
- "It used to work fine, then..."
- Pattern: One-time event triggered by change

### Fault Tree Analysis (FTA)
**Best for:** Complex technical systems where you need to understand all pathways that could lead to a top-level failure  
**Requires:** Good system knowledge; logical/engineering thinking; often a diagram tool  
**Strengths:** Rigorous logical decomposition; AND/OR gates capture combined vs. independent failures; quantifiable if failure rate data available  
**Limitations:** Top-down only; time-intensive; requires deep technical knowledge  
**Use when:**
- System: Technical or mixed technical/human
- Complexity: Complex
- Scope: System → Organizational
- Regulatory requirements for formal safety analysis (aviation, nuclear, medical devices)
- Multiple failure modes could combine to cause the top event

### Failure Modes and Effects Analysis (FMEA)
**Best for:** Proactive risk analysis — identifying how something could fail BEFORE it does  
**Requires:** Access to people with design/process knowledge; ability to score severity, occurrence, and detection  
**Strengths:** Systematic; produces risk priority numbers (RPN); actionable  
**Limitations:** Resource-intensive; often produces very long lists that need prioritization  
**Use when:**
- Intent: Proactive
- New process or product design
- Process change or supplier change planned
- Regulatory requirements (FDA, ISO, IATF, etc.)
- Want to prioritize which failure modes need the most attention

**RPN = Severity × Occurrence × Detection** (each scored 1-10)

### Pareto Analysis
**Best for:** When there are multiple known failure modes and you need to prioritize which to address first  
**Requires:** Quantitative data on frequency, cost, or impact of different failure types  
**Strengths:** Focuses effort on the vital few causes that account for most impact (80/20 rule)  
**Limitations:** Does not explain causes — only identifies what to prioritize; requires data  
**Use when:**
- Data: Rich (counts, frequencies, costs)
- Pattern: Recurring, with data over time
- Multiple different types of defects/failures exist
- Question is "what should we fix first?" rather than "why did this happen?"

### Swiss Cheese Model
**Best for:** Safety incidents and adverse events where multiple layers of defense were breached  
**Requires:** Knowledge of what protective layers/barriers existed and which failed  
**Strengths:** Powerfully communicates how rare failures happen despite multiple defenses; highlights systemic gaps; excellent for safety culture discussions  
**Limitations:** More conceptual/communication tool than analytical method; works best in combination with barrier analysis  
**Use when:**
- System: Sociotechnical with safety layers
- Domain: Healthcare, aviation, nuclear, military operations, industrial safety
- A serious adverse event occurred despite apparently adequate safeguards
- Human factors involved along with systemic conditions

### Barrier Analysis
**Best for:** Systematically examining which controls, defenses, or protections failed or were absent  
**Requires:** Knowledge of what barriers were or should have been in place  
**Strengths:** Directly actionable — each failed barrier points to a corrective action  
**Limitations:** Requires prior knowledge of what barriers should exist  
**Use when:**
- Domain: Safety-critical industries
- Complementary to Swiss Cheese Model
- Need to identify specific control failures
- Regulatory frameworks require barrier/control documentation

### Control Charts
**Best for:** Process variation analysis — distinguishing common cause variation from special cause events  
**Requires:** Sequential quantitative data over time  
**Strengths:** Statistically valid; shows process stability; distinguishes signal from noise  
**Limitations:** Requires data; not appropriate for single events  
**Use when:**
- Data: Rich, sequential, time-series
- Pattern: Recurring or trending
- Question is whether the process is stable or has shifted
- Manufacturing, clinical quality, service performance metrics

### Bowtie Analysis
**Best for:** Visualizing and managing risk for ongoing operations — threats on the left, top event in the center, consequences on the right  
**Requires:** Clear definition of the top hazardous event; knowledge of causes and consequences  
**Strengths:** Bidirectional; clearly shows prevention controls (left) vs. mitigation controls (right); excellent for regulatory and communication purposes  
**Limitations:** More of a risk management/communication tool than a discovery tool  
**Use when:**
- Intent: Proactive OR reactive (understanding ongoing operational risk)
- Domain: Oil & gas, aviation, railways, process industry, HSE management
- Regulatory compliance and bow-tie risk registers
- Need to show stakeholders how risks are controlled

### AcciMap
**Best for:** Complex accidents with organizational and sociotechnical contributing factors  
**Requires:** Access to investigation reports, organizational knowledge, time for thorough analysis  
**Strengths:** Maps failures across multiple system levels from government/regulatory → organizational → management → physical; reveals systemic issues invisible at lower levels  
**Limitations:** Complex to construct; requires significant time and domain expertise  
**Use when:**
- Complexity: Complex
- Scope: Organizational → Systemic
- Multiple organizational levels contributed to the event
- Previous RCAs found "human error" without addressing systemic contributors
- Major accident investigation (Rasmussen framework)

---

## Tool Combinations by Problem Type

### Classic quality defect (manufacturing)
1. Pareto → identify top defect types
2. Fishbone → brainstorm causes for top defect(s)
3. 5 Whys → drill down on most likely causes

### Software system outage
1. Change Analysis → did anything deploy recently?
2. Fault Tree → map all failure pathways
3. 5 Whys → on confirmed failure paths

### Healthcare adverse event / patient safety
1. Timeline reconstruction
2. Swiss Cheese → map defensive layer failures
3. Barrier Analysis → detail each failure
4. AcciMap (for serious events) → systemic/organizational factors

### Safety incident (industrial/military)
1. Timeline reconstruction
2. Swiss Cheese or AcciMap → systemic view
3. Barrier Analysis → specific control failures
4. Bowtie → ongoing risk management

### Unknown/mysterious problem
1. Kepner-Tregoe → IS/IS NOT to discriminate hypotheses
2. Fishbone → organize possible causes
3. 5 Whys → drill confirmed cause

### New product/process design (proactive)
1. FMEA → systematic failure mode identification
2. FTA → for high-severity failure modes
3. Bowtie → ongoing operational controls

### Recurring problem with data
1. Pareto → prioritize
2. Control Charts → distinguish common vs. special cause
3. 5 Whys or Fishbone → investigate confirmed special causes
