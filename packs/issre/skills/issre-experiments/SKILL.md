---
name: issre-experiments
description: Use when designing and reporting ISSRE evaluations: validation and its limits for RES, realistic case studies for tools, baseline results and a reproducibility package for benchmarks, and dataset statistics for dataset papers. Lists what to report. Does not run experiments.
---

# ISSRE experiments

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ISSRE2026.

- RES papers must "explain the validation process and its limitations clearly".
- Tool papers include "experiments with realistic case studies".
- Dataset papers describe "(iii) dataset structure and statistics".
- Benchmark papers include "task definitions and evaluation metrics, (iii) baseline results, and (iv) reproducibility package".
- PER papers include empirical studies "conducted using various research methodologies".
- The call states no statistical rule.

## Report this (advice)

| Item | Detail |
|---|---|
| Subjects | Systems, versions, size, why representative |
| Faults or failures | Source, injection or real, how labelled |
| Metrics | Reliability measures, detection, repair or coverage, with the definition |
| Baselines | Versions and settings |
| Statistics | Repeats, tests, effect sizes |
| Threats to validity | Internal, external, construct |
| AI components | Model, data split, nondeterminism handling |

## Output

```text
[Subjects justified] yes/no [Baselines fair] yes/no [Statistics stated] yes/no [Threats to validity] yes/no
```

## Reverify each cycle

- The category paragraphs for what evidence each expects.
