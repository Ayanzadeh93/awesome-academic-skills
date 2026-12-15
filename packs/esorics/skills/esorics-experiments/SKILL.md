---
name: esorics-experiments
description: Use when designing the security evidence for an ESORICS paper: the call states no evaluation rules, so this lists what to report, namely threat model, attack or proof setup, baselines, cost and limits. Lists what to report. Does not run experiments.
---

# ESORICS experiments and evidence

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ESORICS-2026.

- The call states no evaluation, benchmark, statistics or ethics rule.
- Topics include "Security and Privacy of Systems based on Machine Learning and AI", "Artificial Intelligence for Security" and "Security Economics and Metrics", which show that measured evaluations are in scope.
- The page budget is tight (16 pages, 20 including references and appendices) and committee members "are not required to read" appendices, so the evidence needed for each claim must sit in the body.

## Report this (advice)

| Item | Detail |
|---|---|
| Threat model | Attacker goals, capabilities, knowledge, what is out of scope |
| Claim | Security property, proof or measured success rate |
| Setup | Datasets, systems, versions, hardware, parameters |
| Baselines | Strongest known attacks or defences, same budget |
| Cost | Time, memory, communication, utility loss |
| Statistics | Repeats, confidence intervals, failure cases |
| Limits | Assumptions that may not hold in practice |

## Output

```text
[Threat model explicit] yes/no [Baselines are the strongest known] yes/no [Evidence in body not appendix] yes/no [Limits stated] yes/no
```

## Reverify each cycle

- Whether the call adds ethics, disclosure or artifact requirements.
