---
name: sat-experiments
description: Use when designing or auditing the experimental evaluation of a SAT paper: instance sets, solver versions, time and memory limits, PAR scores and cactus plots, answer validation and honest reporting of unsolved instances. Does not run experiments.
---

# SAT experiments

## What the call says

For papers reporting experimental results, the 2026 call strongly encourages authors to make their data and implementation available with the submission. Case-study and application papers should describe details, weaknesses and strengths. Case studies and "reports on insightful findings based on rigorous experimentation" are in scope. A supplement with detailed experimental data may be submitted, and it is consulted at the reviewers' discretion. Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp.

## Plan the evaluation

```text
RQ1 Does the technique solve more instances than <baseline> within the same limits?
RQ2 On which families does it help, and on which does it hurt?
RQ3 What does the new component cost in time and memory?
RQ4 Are the answers correct, as checked by <method>?
```

## Protocol checklist

| Item | Record |
|---|---|
| Instances | Source, number, family, selection rule, exclusions with reasons |
| Solvers | Name, version or commit, command line, how options were chosen |
| Resources | CPU model, memory limit, time limit, operating system, cores per run |
| Runs | Number of runs and seeds for randomised solvers |
| Outcomes | Satisfiable, unsatisfiable, unknown, timeout, memory out, crash, wrong answer |
| Validation | Models checked, proofs checked or answers cross-checked with another solver |

## Report

- Solved counts per family, with satisfiable and unsatisfiable split.
- A penalised average run time for timeouts, such as PAR-2, with the penalty stated, and a cactus or scatter plot.
- Uniquely solved instances, since they show where a method adds value.
- Failures. A wrong answer is a soundness bug.

PAR scores and cactus plots are common practice in the field. They are advice, not requirements in the call.

## Fairness

Tune the baselines as carefully as your method, or say that you did not. Keep the instance set fixed before running. Do not choose the families after seeing the results.

## For tool papers

The call expects a publicly available artifact with a usage description or manual. Make the instances and scripts part of it so a reader can rerun the main table.

## For encodings and applications

Report instance sizes, encoding size in variables and clauses, and the solver and settings that were used.

## Output

```text
[RQs] <n> [Instance sets with source and rule] yes/no
[Solver versions and options] yes/no [Limits stated] yes/no
[Answers validated by] models/proofs/cross-check/none
[Unsolved, crashes and wrong answers reported] yes/no
[Data and code with the submission] yes/no
```

## Reverify each cycle

- The call's wording on data and implementation availability.
