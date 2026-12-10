---
name: seams-experiments
description: Use when planning or auditing the evidence in a SEAMS paper: scenarios and uncertainty, baselines, repeated runs of adaptive behaviour, guarantees versus measurements, case studies, and the criteria that differ by paper type. Does not run anything.
---

# SEAMS experiments

## What the call asks of evidence

The criteria differ by paper type, from the 2027 call. A full paper is judged on novelty, relevance, soundness, presentation and verifiability. A short paper is judged on novelty, the soundness of its research plan and presentation. An industry paper is judged on practical relevance, credibility, potential to inform practice and research, and presentation. Read on 2026-12-10.

## Match evidence to type

| Type | What evidence looks like |
|---|---|
| Full | A complete evaluation: scenarios, baselines, repeated runs, threats |
| Short | A research plan with a feasibility check and a clear way to evaluate it |
| Industry | A credible account of what was done, with data from practice and its limits |

## Evaluate adaptive behaviour honestly

An adaptive system behaves differently over time and across runs. So the evaluation needs more than one run on one scenario.

- **Scenarios.** Cover the range of uncertainty the system is meant to handle, including ones where it should not adapt.
- **Baselines.** Compare with no adaptation, with a static policy and with the strongest published approach you can run.
- **Repetitions.** Repeat runs where randomness or the environment varies. Report the distribution, not only a mean.
- **Metrics.** Say what you measure over time: violations of a goal, time to recover, cost of adaptation, overhead.
- **Overhead.** Report the cost of the loop itself.

## Guarantees and measurements

If you claim a guarantee, test its assumptions, and show what happens when they fail. If the evidence is measured, do not word it as a guarantee.

## Learning inside the loop

If a learned component makes decisions, record the model, data, training protocol and the version. Show behaviour under a shift in the environment, since that is where adaptive systems break.

## Case studies and industry evidence

Give the context: system, domain, scale and the role of the people involved. If an NDA limits detail, say what you withheld.

## Threats to validity

List what you could not remove, such as limited scenarios, simulated environments or a single subject system, and say what you did about it.

## Output

```text
[Type and criteria] full / short / industry [Scenarios incl. non-adaptation cases] yes/no
[Baselines] <list> [Repetitions and distribution reported] yes/no
[Overhead of loop reported] yes/no [Threats] yes/no
```

## Reverify each cycle

- The criteria for each paper type.
