---
name: icws-experiments
description: Use when designing or reporting ICWS evaluations: QoS measurement, service datasets and benchmarks, LLM and agent service benchmarks, case studies and the dataset-and-benchmark theme. The call sets no experimental standard. Does not run experiments.
---

# ICWS experiments

## What the 2026 pages state

The call sets no experimental standard. It lists a theme, "Datasets and Benchmarking for Service Computing Community", with topics "Development and sharing of standard datasets", "Establishment of reliable and meaningful benchmarks", "Techniques for dataset creation, pre-processing, curation, and management", "Novel methodologies for performance evaluation using established benchmarks", and "Benchmarks for large language model services" and "for LLM agent services". It also says the optional artifact materials let "reviewers better assess the quality and reproducibility of the reported results". Read on 2026-12-15 from https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and /info-for-authors/. The rest is advice.

## Choose the evidence

| Claim | Evidence |
|---|---|
| Better service recommendation or selection | Public QoS or service datasets, standard metrics (for example accuracy or ranking error), baselines on the same splits |
| Better composition or orchestration | Workflows on realistic service graphs, with cost, latency and success rate |
| QoS prediction or SLA management | Time-aware evaluation, not random splits where time matters |
| LLM or agent services | A benchmark with prompts, model versions, tool or MCP setup and failure analysis |
| Security or trust | Threat model, attack scenarios and measured effect |
| A new dataset | Collection method, size, license, quality checks and baseline results |

## Reporting checklist

| Item | Report |
|---|---|
| Datasets | Name, version, split, preprocessing |
| Baselines | Re-run or quoted, and with the same data |
| Metrics | Definitions and statistical treatment |
| Environment | Hardware, cloud, model versions |
| Randomness | Seeds and repeats |
| Cost | Inference or API cost for LLM services |

## Output

```text
[Datasets and splits stated] yes/no [Baselines on the same data] yes/no [Repeats and variance] yes/no [LLM versions and prompts stated] yes/no/n.a.
```

## Reverify each cycle

- The Datasets and Benchmarking theme and the artifact description.
