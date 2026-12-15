---
name: islped-experiments
description: Use when planning or reporting ISLPED evaluations: silicon, post-layout and RTL power numbers, circuit simulations, architecture and system models, AI accelerator benchmarks, and the proof of implementation the design contest asks for. Does not run experiments.
---

# ISLPED experiments

## What the 2026 call states

The call sets no experimental rule for papers. The design contest page asks for "proof of implementation such as silicon chips, boards, system photographs, and software", and says "entries focused solely on optimization techniques or algorithms, or based only on tools or simulations without an actual implementation, are not suitable for the contest". Read on 2026-12-15 from https://islped.org/2026/call-for-papers/ and https://islped.org/2026/call-for-low-power-designs/. Everything else below is advice.

## Choose the evidence

| Claim | Evidence |
|---|---|
| A circuit or device saves energy | Silicon measurements, or post-layout simulation with extracted parasitics and corners |
| An architecture saves power | RTL or gate-level power from a synthesis flow at a stated library and corner, with workload activity |
| A system or software policy saves energy | Measurements on a real platform with a power meter, or a validated model |
| An AI accelerator is efficient | Throughput and energy for named networks, with precision, batch size and memory included |
| An EDA method helps | Runtime and quality of result against a baseline flow on public designs |

## Reporting checklist

| Item | Report |
|---|---|
| Operating point | Node, voltage, frequency, temperature, process corner |
| Workload | Source, activity factors, input sets |
| Baseline | The state of the art at the same point |
| Power breakdown | Dynamic, leakage, memory, I/O. Say what is excluded |
| Overheads | Area, timing, accuracy |
| Variation | Samples, corners or Monte Carlo runs |
| Industrial track | Scale of the design and what was learnt |

## Output

```text
[Operating point stated] yes/no [Baseline at same point] yes/no [Power breakdown and exclusions] yes/no [Overheads and variation] yes/no
```

## Reverify each cycle

- The design contest eligibility line and the call's track descriptions.
