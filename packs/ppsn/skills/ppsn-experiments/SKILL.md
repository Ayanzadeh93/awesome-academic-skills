---
name: ppsn-experiments
description: Use when designing or auditing the empirical study of a PPSN paper: benchmark suites, budgets, repeated runs with seeds, statistical tests, parameter tuning fairness, performance profiles and anytime behaviour. Does not run experiments.
---

# PPSN experiments

## What the site says

PPSN invites "carefully crafted empirical studies" as well as mathematical results, on all types of iterative optimization heuristics. The pages give no checklist, so the protocol below is community practice and not a requirement of the call. Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/.

## Plan the study

```text
RQ1 Which algorithm reaches the target quality with the smaller budget on <problem class>?
RQ2 How does performance vary with problem dimension, instance structure and budget?
RQ3 How sensitive is each algorithm to its parameters?
RQ4 Where does the proposed method fail?
```

## Protocol checklist

| Item | Record |
|---|---|
| Problems | Benchmark suite and version, instance IDs, dimensions, selection rule |
| Algorithms | Variant, source or implementation, parameter values |
| Tuning | How parameters were chosen for each algorithm, with the same effort |
| Budget | Function evaluations or time, and whether the budget scales with dimension |
| Repetitions | Number of independent runs and seeds |
| Measures | Fixed-target runtime, fixed-budget quality, anytime curves or performance profiles |
| Statistics | Tests or intervals, with correction for multiple comparisons, and effect sizes |
| Platform | Hardware and software if time is the measure |

## Report

- Results per problem, not only an average rank.
- Anytime behaviour: how quality evolves with the budget. A final value hides it.
- Variability across runs: medians with quantiles or boxplots, not only means.
- Where the method loses.

## Fairness

Tune baselines with the same budget as your method, or say that you did not. Use the same budget and the same evaluation counting for all methods. Report which failures or restarts were counted.

## Theory papers with experiments

Use experiments to illustrate a bound, for example to show that the bound is tight or loose in practice, and say that they illustrate and do not prove.

## Reproducibility link

Host code, configurations, seeds and raw results separately, for example on Zenodo, and cite them in the paper, as the site suggests for supplementary material.

## Threats

State threats to validity: benchmark representativeness, parameter tuning, implementation differences and stochastic variation.

## Output

```text
[RQs] <n> [Benchmark suite and instances stated] yes/no [Budget and measure stated] yes/no
[Runs and seeds] <n> [Statistics with correction] yes/no
[Baselines tuned fairly] yes/no [Failures reported] yes/no
```

## Reverify each cycle

- Any benchmarking rule on the next edition's call.
