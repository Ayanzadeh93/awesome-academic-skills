---
name: icsoc-experiments
description: Use when designing or reporting ICSOC evaluations: service workloads, cloud, edge and IoT testbeds, case studies and industry evidence, with the reproducibility statement the submission form asks for. Does not run experiments.
---

# ICSOC experiments

## What the 2026 call states

The call gives no experimental standard. It states that authors "are urged to publicly share all research artifacts such as datasets, source code, and supplementary materials as part of their submission", and that during submission "authors are requested to provide the Artifact Availability and Reproducibility Statement, which will be taken into account by the reviewers". Read on 2026-12-15 from https://icsoc2026.it.p.lodz.pl/call-research-papers.html. What follows is advice for the kinds of evidence the community uses.

## Choose the evidence

| Claim | Evidence |
|---|---|
| A new composition or orchestration approach | Benchmarks on realistic service graphs, with the baseline orchestrator |
| An edge or cloud-continuum framework | A testbed or simulation with stated topology, load and failure model |
| An AI-as-a-service approach | Datasets, model versions, serving setup and latency or accuracy trade-off |
| A monitoring or adaptation method | Traces or production data, with the adaptation policy and its cost |
| An industry result | A case with context and lessons, as the Industry track asks for |

## Reporting checklist

| Item | Report |
|---|---|
| Environment | Hardware, cloud region and instance types, software versions |
| Workload | Source, size, arrival process |
| Metrics | Latency percentiles, throughput, cost, availability, accuracy, energy where relevant |
| Repetitions | Number of runs and the spread |
| Baselines | The state of the art, configured fairly |
| Cost | What it costs to rerun, since the artifact call asks for low-cost replication |

## Output

```text
[Environment stated] yes/no [Workload source stated] yes/no [Baseline fair] yes/no [Variance reported] yes/no
[Reproducibility statement drafted] yes/no
```

## Reverify each cycle

- The reproducibility sentence in the next call.
