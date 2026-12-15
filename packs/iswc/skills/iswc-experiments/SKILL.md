---
name: iswc-experiments
description: Use when designing and reporting ISWC evidence: reviewers score technical soundness and rigor and reproducibility including evaluation, so claims need matched evidence, assumptions and limits. Lists what to report. These are the 2024 rules. Does not run experiments.
---

# ISWC experiments and evidence

## What the call states

Read on 2026-12-15 from the ISWC 2024 Call for Research Track Papers (https://iswc.umbc.edu/call-for-research-track-papers/), the latest full call that could be read. These are the 2024 rules. The ISWC 2026 call pages (https://iswc2026.semanticweb.org/#/calls) are a JavaScript shell that could not be read; the only 2026 facts used here come from the ISWC 2026 publicity post (https://mailman.zih.tu-dresden.de/groups/public/dl/2026/006883.html). The live call wins.

- The track welcomes "original and replicable research showing evidence of significant contribution to the Semantic Web".
- Review criteria: "Technical soundness" and "Rigor and reproducibility of the work (including evaluation)".
- "Papers must provide a clear statement of their claims, argue how the results of the paper substantiate their claims, clarify any technical assumptions and/or known limitations".
- The call states no statistics or benchmark rule.

## Report this (advice)

| Item | Detail |
|---|---|
| Claims | One sentence each, each tied to a result |
| Data | Knowledge graphs, ontologies or datasets, versions, size, license |
| Baselines | Strongest known systems, same inputs |
| Metrics | Definition and why they fit the claim |
| Statistics | Repeats, significance, failure cases |
| Assumptions and limits | Stated before the evaluation, not after |
| Language models | Model, version, prompts, parameters if used |

## Output

```text
[Each claim has evidence] yes/no [Baselines fair] yes/no [Assumptions and limits stated] yes/no
```

## Reverify each cycle

- The review criteria list.
