---
name: itc-experiments
description: Use when planning or reporting ITC results: silicon and production evidence, fault coverage and test time against a baseline, diagnosis and yield data, AI-for-test evaluation and the industrial case study form. The calls set no experimental rule. Does not run experiments.
---

# ITC experiments

## What the calls state

The calls set no experimental standard. They ask for "hands-on industrial experience" alongside research, list "Silicon case studies" and "Industrial Case Study & Application Test" among the topics, and ask each submission to describe "the work's status, contribution, novelty, and significance". Read on 2026-12-15 from the 2027 and 2026 call PDFs on https://www.itctestweek.org/. Everything below is advice.

## Choose the evidence

| Claim | Evidence |
|---|---|
| A new test method raises coverage or cuts time | Fault coverage and pattern count or test time on named benchmarks or designs, with the baseline tool or flow |
| A DFT structure is worth its cost | Area, timing and power overhead measured at the same node |
| A diagnosis or debug method works | Failing-die data, localization accuracy, how ground truth was obtained |
| A yield or adaptive-test method helps | Lot data, escape rate or DPPM, sample size and period |
| An AI method helps test | Dataset origin, split, model, and the metric the test engineer cares about, with a non-AI baseline |
| An optical or 3D test method works | Measurements on the structure, with the electrical and optical domains both covered |

## Reporting checklist

| Item | Report |
|---|---|
| Design and technology | Node, size, package type |
| Fault model and flow | What is targeted, the tools and settings |
| Data volume | Dies, lots, patterns, duration |
| Baseline | Production or state-of-the-art flow, same data |
| Overheads | Area, test time, power, cost |
| Confidentiality | What was withheld and how that limits the claim |

## Output

```text
[Status of evidence] simulation/silicon/production [Baseline on the same data] yes/no [Overheads reported] yes/no [Sample size stated] yes/no
```

## Reverify each cycle

- The call's track descriptions for what evidence each expects.
