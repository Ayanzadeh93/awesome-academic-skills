---
name: cp-experiments
description: Use when designing or auditing the evaluation of a CP paper: benchmark selection, solver and model versions, limits, optimal and best-found solutions, anonymised code and data links, and honest reporting of failures. Does not run experiments.
---

# CP experiments

## What the call says

Supplemental material such as experimental results or code may be referenced only if it does not reveal the authors, for example using anonymous.4open.science. Papers must be self-contained and understandable without supplemental material, so the experiments that support the main claim belong in the body. Application papers should demonstrate the effectiveness of CP on real-world problems and give generalisable insights. Read on 2026-12-14 from https://satlive.org/2026/01/20/cp26-cfp.html.

## Plan the evaluation

```text
RQ1 Does the technique find better solutions or prove optimality faster than <baseline>?
RQ2 On which problem families does it help or hurt?
RQ3 What does the new component cost in time and memory?
RQ4 For application papers: does the solution meet the real requirements?
```

## Protocol checklist

| Item | Record |
|---|---|
| Instances | Source, number, family, selection rule, exclusions with reasons |
| Solvers and models | Name, version, modelling language, search strategy, parameters |
| Resources | CPU, memory limit, time limit, threads per run |
| Runs | Number of runs and seeds for randomised search |
| Outcomes | Solved to optimality, best solution found, infeasible, timeout, memory out, crash |
| Validation | Solutions checked by an independent checker or solver |

## Report

- Solved or optimal counts per family and the best bound or objective where not solved.
- Time to first and to best solution for optimisation problems, which may matter more than proof time.
- Uniquely solved instances and cases where the method is worse.
- For models, the model size and a note on which constraints were used.

## Fair comparison

Give baselines the same tuning effort, or say that you did not. Compare solvers at equal resource limits. Fix the instance set before running.

## Application papers

Add: the real data or its realistic generator, the constraints that came from stakeholders, results against the current practice, and how the solution was validated by the user of the system. Report what could not be modelled.

## Anonymity of code and data

The call's example is an anonymising mirror. Use one for any link in the submission. Remove author names from file headers, logs and notebooks.

## Output

```text
[RQs] <n> [Instance sets with source and rule] yes/no
[Versions and parameters] yes/no [Limits stated] yes/no
[Solutions validated by] checker/cross-solver/none
[Failures and worse cases reported] yes/no [Links anonymous] yes/no
```

## Reverify each cycle

- The call's rule on supplemental material.
