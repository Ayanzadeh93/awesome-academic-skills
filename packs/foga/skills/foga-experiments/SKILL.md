---
name: foga-experiments
description: Use when reporting FOGA empirical work: the call welcomes carefully crafted empirical studies and lists benchmarking topics including performance measures, benchmark selection and statistical aspects, but sets no experimental rule. Lists what to report. Does not run experiments.
---

# FOGA experiments

## What the call states

Read on 2026-12-15 from https://naco.liacs.nl/foga2025/ (home) and https://naco.liacs.nl/foga2025/submission (paper submission).

- "Submissions covering the entire spectrum of work, ranging from rigorously derived mathematical results to carefully crafted empirical studies, are invited."
- Benchmarking is a topic: "performance measures, the selection of meaningful benchmark problems, and statistical aspects".
- The call sets no experimental protocol, repeat count or statistics rule. Supplementary material "is welcome but should not be essential to understand the paper".

## Report this (advice)

| Item | Detail |
|---|---|
| Algorithm | Full pseudocode and every parameter setting |
| Problems | Source, dimension, instance generation, why meaningful |
| Budget | Evaluation budget or stopping rule |
| Runs | Number of independent runs and seeds |
| Measures | Fixed-target or fixed-budget measures, with the definition |
| Statistics | Tests or confidence intervals, with corrections for multiple comparisons |
| Fit to theory | If a theorem is tested, show the prediction and the measurement together |

## Output

```text
[Parameters complete] yes/no [Runs and seeds stated] yes/no [Statistics stated] yes/no [Budget stated] yes/no
```

## Reverify each cycle

- The topic list for benchmarking and whether the call adds experimental rules.
