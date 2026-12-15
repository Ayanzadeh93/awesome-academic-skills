---
name: tacas-experiments
description: Use when designing or auditing the evaluation of a TACAS paper: benchmarks, baselines, resource limits, repeated runs, unknown and timeout results, and the tool-paper requirement to benchmark against other tools and earlier versions. Does not run experiments.
---

# TACAS experiments

## What the call says about evaluation

- Research papers: "supported by experimental validation" where applicable.
- Regular tool papers: "present benchmarking of the tool including comparisons with other tools and previous versions".
- Case-study papers: "detailed results on the application of formal techniques".
- Tool demonstration papers: "it is not required to perform a thorough evaluation".

Read on 2026-12-14 from https://etaps.org/2027/conferences/tacas/. Tool and demonstration papers must also pass artifact evaluation, whose first criterion is "consistency with and replicability of results presented in the paper".

## Plan before running

Write the research questions first.

```text
RQ1 Does the technique solve more instances than <baseline> within the same limits?
RQ2 How does run time scale with <size parameter>?
RQ3 What does the new component cost, and what does it buy?
RQ4 Where does it fail, and why?
```

## Protocol checklist

| Item | What to record |
|---|---|
| Benchmarks | Source, version, count, selection rule, any exclusions and why |
| Baselines | Tool, version, configuration, how its options were chosen |
| Resources | CPU model, cores, memory limit, time limit, operating system |
| Isolation | Whether runs were pinned, parallel or alone |
| Repetition | Number of runs for any nondeterministic tool and the measure of spread |
| Outcomes | Solved, unsolved, timeout, out of memory, crash, wrong answer |
| Validation | How you checked answers, such as witnesses or certificates, or cross-checks with another tool |

## Report all outcomes

A table of "solved instances" hides the crash and wrong-answer rows. Report them. A wrong answer from a verifier is a soundness bug and the most serious result on the table. If you found one, say how it was fixed.

## Scatter and cactus plots

State the axis scale, the timeout line and what is plotted when a run fails. Keep one plot per research question.

## Ablations

Switch the new component off and report the change. For a new version of a tool, compare with the previous release on the same inputs and also report where the new version is worse.

## Case studies

Report the model size, the properties checked, the effort in person time if it is part of the message, and what a practitioner should take away beyond TACAS. The call requires a conclusion of interest to the research community around the case.

## Threats

List threats to validity: benchmark bias, tuning of your tool but not the baselines, hardware difference between machines, and nondeterminism.

## Output

```text
[RQs] <n> [Benchmarks with source and selection rule] yes/no
[Baselines with versions and configs] yes/no [Resource limits stated] yes/no
[Crashes and wrong answers reported] yes/no [Repeated runs for nondeterminism] yes/no
[Ablation or previous-version comparison] yes/no/n.a.
```

## Reverify each cycle

- The evaluation expectations for each category on the TACAS page.
