---
name: foga-reproducibility
description: Use when making a FOGA paper's results repeatable: the call welcomes supplementary material that is not essential and describes no artifact or code policy. Lists what to record. Does not host files.
---

# FOGA reproducibility

## What the call states

Read on 2026-12-15 from the FOGA 2025 paper-submission page, https://naco.liacs.nl/foga2025/submission.

- "Supplementary material is welcome but should not be essential to understand the paper."
- The pages describe no artifact evaluation, no code-release rule and no badges.
- The review is double-blind, so any link in the submission should be anonymous.

## Record this (advice)

| Item | Detail |
|---|---|
| Algorithms | Exact variants and parameters in the paper or supplement |
| Random seeds and generators | Stated so runs can be rerun |
| Benchmark versions | Suite name and version |
| Software | Library versions and the commit used |
| Data | Raw run data in a repository released after acceptance |
| Proofs | Complete proofs in the paper or a supplement, with the key idea in the text |

## Output

```text
[Supplement not essential] yes/no [Seeds and versions recorded] yes/no [Anonymous link in submission] yes/no/n.a. [Raw data plan] <text>
```

## Reverify each cycle

- Whether the call adds a code or data policy.
