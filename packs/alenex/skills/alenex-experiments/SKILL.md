---
name: alenex-experiments
description: Use when designing and reporting ALENEX experiments: the call asks for an extensive experimental analysis of nontrivial results with all details needed to verify them, reproducible and verifiable implementations, and software and data in a reviewer-accessible repository. Does not run experiments.
---

# ALENEX experiments

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ALENEX26.

- "Typical submissions will include an extensive experimental analysis of nontrivial algorithmic results."
- "All details needed to verify the results must be provided." Proofs and experimental details that do not fit go in an appendix, with pointers from the main text.
- "Experimental and implementation results (independent of paper type) must be reproducible and verifiable."
- Authors are encouraged to place software and data "in a repository accessible to the reviewers" and to say which materials will remain public if accepted.
- The call gives no specific hardware, timing or statistics rule.

## Report this (advice)

| Item | Detail |
|---|---|
| Machine | CPU, cores, memory, compiler and flags, operating system |
| Inputs | Source, size, generation procedure, seeds |
| Baselines | Versions, parameters, how they were tuned |
| Metrics | Running time, memory, solution quality, with repeat count |
| Statistics | Median or mean with spread, not a single run |
| Scaling | Behaviour as size grows |
| Negative results | Inputs where the method loses |

## Output

```text
[Machine and compiler stated] yes/no [Inputs reproducible] yes/no [Baselines versioned] yes/no [Repeats and spread reported] yes/no
```

## Reverify each cycle

- The reproducibility sentence and whether the call adds a checklist.
