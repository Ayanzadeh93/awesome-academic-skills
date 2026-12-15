---
name: sdm-experiments
description: Use when designing and reporting SDM experiments: the call states no evaluation rules except that LLM-based methods or LLM comparisons need enough detail for transparency and reproducibility. Lists what to report in eight pages. Does not run experiments.
---

# SDM experiments

## What the call states

Read on 2026-12-15 from the SDM'26 call for contributions as posted by the SIAM SDM publicity chairs on 30 March 2026 to the IFI-CI-Event mailing list (https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html). The official siam.org call page could not be read from this environment, so this is a copy of the call, not the page itself. The next edition's call wins.

- The call copy states no benchmark, statistics or evaluation rule.
- LLMs: "If the proposed research method involves the use of LLMs or comparison against existing LLMs, the paper needs to provide sufficient details on the methodology and implementation to ensure transparency and reproducibility (e.g., adding a paragraph on 'use of large language model')."
- Only eight pages are reviewed in full; references and appendices "may not be reviewed".

## Report this (advice)

| Item | Detail |
|---|---|
| Datasets | Source, size, preprocessing, splits, licence |
| Baselines | Strongest relevant methods, tuned equally |
| Metrics | Definition, and why they match the task |
| Statistics | Repeats, seeds, intervals or tests |
| Scale | Runtime and memory against data size |
| Ablations | Each component that carries the claim |
| LLM use | Model, version, prompts, parameters (if used in the method) |

## Output

```text
[Datasets and splits stated] yes/no [Baselines fair] yes/no [Variance reported] yes/no [LLM paragraph present] yes/no/n.a.
```

## Reverify each cycle

- The LLM paragraph and any new evaluation rule.
