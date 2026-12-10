# coresident-plugins

Three Claude Code plugins shared for feedback.

| Plugin | What it does |
|---|---|
| `field-epi-investigation` | CDC-style 10-step outbreak investigation with scripts for line lists, epi curves, attack rates, ORs, contact tracing. |
| `cerc-crisis-communicator` | Crisis communication coaching using the CDC CERC framework. |
| `command-risk-brief` | SBAR risk brief for a commander: timed script, one-slide pptx, AR 25-50 BLUF memo, HPCON/FPCON recommendation. |

## Install

```
/plugin marketplace add <github-user>/coresident-plugins
/plugin install field-epi-investigation@coresident-plugins
/plugin install cerc-crisis-communicator@coresident-plugins
/plugin install command-risk-brief@coresident-plugins
```

Then `/reload-plugins`.

## Feedback

Please open a GitHub Issue: what you tried, what you expected, what happened.

**Not medical, legal or official guidance.** These are drafting aids. Verify against current CDC/DHA/service guidance. Never enter PHI/PII or real patient data.
