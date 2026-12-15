---
name: icdcs-experiments
description: Use when designing and reporting ICDCS experiments: the call states no evaluation rules, only an encouraged anonymised repository with code, scripts and data. Lists what to report for a distributed-systems claim within eleven pages. Does not run experiments.
---

# ICDCS experiments

## What the call states

Read on 2026-12-15 from the ICDCS 2026 call for papers (https://icdcs2026.icdcs.org/calls/call-for-papers/) and the conference site (https://icdcs2026.icdcs.org/). These are the 2026 rules for the 46th ICDCS (Seoul, 22 to 25 June 2026); the ICDCS 2027 call could not be read from this environment. The next edition's call wins.

- The call states no benchmark, statistics or evaluation rule.
- "To encourage reproducibility, we encourage the authors, whenever it is possible, to include in their paper a link to an anonymised GitHub repository with all source code, scripts and data needed for the reproduction of their results."
- Everything the reviewers need must fit in 11 pages including references and appendices.
- One track is "Deployed/Emergent Applications & Infrastructures, Digital Twins Computing Systems", so a deployment-based evaluation is in scope for that track.

## Report this (advice)

| Item | Detail |
|---|---|
| Testbed | Machines, network, scale, and whether it is real, emulated or simulated |
| Workloads | Source, mix, arrival process, and why they represent the target |
| Baselines | Strongest relevant systems or protocols, configured equally |
| Metrics | Throughput, latency percentiles, availability, cost; define each |
| Failures | Injected faults and timing assumptions, if the claim is about resilience |
| Repeats | Runs, variance or intervals |
| Scale | Behaviour as nodes, load or data grow |
| Ablations | Each design component that carries the claim |

## Output

```text
[Testbed and scale stated] yes/no [Baselines fair] yes/no [Tail latency or variance reported] yes/no [Failure model stated] yes/no/n.a.
```

## Reverify each cycle

- The reproducibility paragraph and any new evaluation rule.
