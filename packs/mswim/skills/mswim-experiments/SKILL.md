---
name: mswim-experiments
description: Use when designing and reporting MSWiM evaluations: the call stresses rigorous performance evaluation, simulation and measurement tools and testbeds but sets no protocol. Lists what to report for models, simulations and measurements. Does not run experiments.
---

# MSWiM experiments

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/MSWIM-2026.

- The venue has "an emphasis on rigorous performance evaluation".
- Topics include analytical models, "simulation languages and tools for wireless systems", "wireless measurements tools and experiences", "tools, prototypes and testbeds", "parallel and distributed simulation" and "correctness, survivability and reliability evaluation".
- The call states no experimental protocol or statistics rule.

## Report this (advice)

| Evaluation type | Report |
|---|---|
| Analytical | Assumptions, derivation steps, validation against simulation or data |
| Simulation | Simulator and version, scenario, mobility and channel models, parameters, seeds, run length, number of runs, confidence intervals |
| Measurement or testbed | Hardware, environment, duration, repetitions, interference conditions |
| Baselines | Versions and settings, same scenarios |
| Sensitivity | How results change with the key parameters |

## Output

```text
[Simulator/testbed and parameters stated] yes/no [Seeds and runs] yes/no [Confidence intervals] yes/no [Baselines identical conditions] yes/no
```

## Reverify each cycle

- The topic list and any evaluation guidance on the official site.
