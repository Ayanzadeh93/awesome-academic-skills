---
name: disc-experiments
description: Use when a DISC paper includes experimental evaluation of a distributed algorithm or system, a topic the 2026 call lists: environment, workload, faults, baselines, repetitions and honest claims. The call sets no protocol, so this is advice. Does not run the experiments.
---

# DISC experiments

## What the call says

"Experimental evaluation of distributed algorithms and systems" is a listed topic. The call also says that "all ideas necessary for an expert to fully verify the central claims in a paper, including experimental results, should be included in the submission". It sets no experimental protocol, no benchmark list and no statistics requirement. Everything below is community-practice advice, not a call requirement. Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/.

## Design

| Decision | Write down |
|---|---|
| Environment | Hardware, network, number of nodes, operating system, software versions |
| Workload | Generator, distribution, request mix, duration and warm-up |
| Faults | Which failures are injected, how, and when |
| Baselines | The closest protocol or implementation, run under the same conditions |
| Metrics | Throughput, latency percentiles, message count, rounds, memory |
| Repetitions | Number of runs and how the spread is reported |

## Claims

- Match each claim to a measurement. A bound proved in the model is not shown by a run.
- Report variation across runs, not a single best run.
- Say where the model of the proof differs from the model of the testbed.
- Show a case where the proposed approach does not win, if there is one.

## Where results go

Put the experiment that carries the main claim within the first 15 pages for a regular paper. The call says material beyond those pages is read at the committee's discretion. Put full tables after that. A brief announcement may present "an experimental result of interest that can be concisely described", within 5 pages.

## Checks before submission

- Every plotted number can be regenerated from stored logs.
- Axes, units and the number of runs are on the figure.
- Fault-injection settings appear in the text.
- A reader could rerun the experiment from the description.

## Output

```text
[Claim ↔ measurement mapped] yes/no [Baselines under same conditions] yes/no
[Runs and spread reported] yes/no [Faults described] yes/no/n.a.
```

## Reverify each cycle

- Whether the next call adds an evaluation or artifact requirement.
