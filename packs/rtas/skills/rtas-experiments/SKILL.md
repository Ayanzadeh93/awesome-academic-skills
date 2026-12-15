---
name: rtas-experiments
description: Use when designing the evaluation of an RTAS paper: a real implementation or industrial case study for Track 1, a real-system use case with an experimental section for Track 2, tail and worst-case timing reported, and simulation or synthetic workloads only when motivated. Does not run the experiments.
---

# RTAS experiments

## What the 2027 call requires

| Track | Requirement |
|---|---|
| 1. Systems and Applications | "Authors must include a section with experimental results performed on a real implementation or demonstrate applicability to an industrial case study or working system." The evaluation or case study "should clearly highlight the key lessons learned". Simulation is acceptable "for architectural simulation, or other cases where authors clearly motivate why it is not feasible to develop and evaluate a real system" |
| 2. Applied Methodologies and Foundations | Papers "must include a section on experimental results, preferably including a case study based on information from a real system". "The use of synthetic workloads and models is acceptable if appropriately motivated and used to provide a systematic evaluation" |

Both tracks also need the paper to state the timing properties it addresses. Read on 2026-12-15 from https://2027.rtas.org/cfp/. The call sets no benchmark list or statistical test. The design points below are advice.

## Timing-specific design

| Decision | Write down |
|---|---|
| Property | Deadline miss ratio, response time, latency percentile, jitter, WCET bound or isolation level |
| Platform | Processor, memory, operating system, kernel configuration, frequency and power settings |
| Workload | Task set or request mix, utilisation, how it was generated or collected |
| Interference | What else runs, and how contention is produced |
| Measurement | Clock source, tracing method, sampling and overhead of the tooling |
| Duration and repetitions | Runs, warm-up, and how rare events are captured |
| Baseline | The closest approach under the same conditions |

## Reporting

- Report the tail, the maximum observed and the bound together. A mean is not evidence for a timing claim.
- Say whether a measured maximum is only an observation and not a proven bound.
- Show how close the analytic bound is to observation, and whether it is safe.
- For a case study, say which parts of the real system are modelled and which are not.
- State plainly when the evaluation uses simulation or synthetic input and why.

## Lessons learned

Track 1 asks for the key lessons. Add a short section on what failed, what was surprising and what a practitioner should do differently.

## Output

```text
[Real implementation or case study] yes/no / motivated simulation [Tail and worst case reported] yes/no
[Platform and tooling overhead stated] yes/no [Lessons or case study from a real system] yes/no
```

## Reverify each cycle

- The two track requirements on the next call.
