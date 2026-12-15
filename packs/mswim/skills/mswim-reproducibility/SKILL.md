---
name: mswim-reproducibility
description: Use when making an MSWiM evaluation repeatable: the call describes no reproducibility, artifact or data policy, so this skill lists what to record for simulations and measurements and tells you where to look for a policy. Does not invent a rule.
---

# MSWiM reproducibility

## What the call states

The EasyChair call, read on 2026-12-15 from https://easychair.org/cfp/MSWIM-2026, states no reproducibility checklist, no artifact evaluation and no data-sharing rule. It lists "tools, prototypes and testbeds" and "simulation languages and tools" among its topics. The official site could not be read, so a policy may exist there.

## Record this (advice)

| Item | Detail |
|---|---|
| Simulator | Name, version, commit and configuration files |
| Scenario | Topology, mobility, traffic and channel parameters |
| Randomness | Seeds and number of runs |
| Measurements | Hardware, firmware, location, dates |
| Scripts | Those that produce each figure |
| Release | Code and traces archived after acceptance, with a persistent identifier |

## Output

```text
[Policy found on official site] yes/no [Configuration files kept] yes/no [Seeds recorded] yes/no [Release plan] <text>
```

## Reverify each cycle

- The official site and submission system for a policy.
