---
name: caise-experiments
description: Use when designing or auditing the evaluation of a CAiSE paper by type: controlled lab evaluation for technology-oriented papers, real-world evaluation for method-oriented papers, argumentation for conceptual papers and sound method for empirical papers. Does not run studies.
---

# CAiSE experiments and evaluation

## What the call says by type

- Technology-oriented technical papers "produce and evaluate some technological artifact (infrastructure, tool, language, or system) in controlled/scoped experiments in lab settings".
- Method-oriented technical papers "evaluate, produce and evaluate some socio-technological artifact" in "a (less controllable) real world setting".
- Conceptual and theoretical papers "typically use a deduction and/or argumentation-based approach" as their evaluation.
- Empirical papers evaluate problem situations or validate solutions by empirical studies, experiments, case studies, experience reports or simulations. The topic, the causal or logical properties and a sound, appropriate method must be stated.
- Technical papers must demonstrate benefits "through a rigorous evaluation".
- Exploratory papers must show pertinence and correctness of the approach for the identified situation.

Read on 2026-12-14 from https://caise2027seville.org/calls/papers/.

## Plan before running

```text
RQ1 Does the artifact or method achieve <goal> for <context>?
RQ2 How does it compare with <baseline or current practice>?
RQ3 What does it cost and where does it fail?
RQ4 What is the expected real-world impact, and what is the evidence?
```

## Checklist by type

| Type | Record |
|---|---|
| Technology oriented | Benchmarks or datasets with source and licence, baselines with versions, resources, repeated runs, metrics, ablations |
| Method oriented | Setting, participants or cases, how they were chosen, procedure, measures, qualitative evidence, threats to validity |
| Conceptual | The argument's structure, assumptions, counter-arguments considered, a worked example |
| Empirical | Research method, sampling, instruments, analysis, ethics, validity and reliability |
| Exploratory | The situation, why existing methods fail with a demonstration, the approach, a rigorous argument or a demonstration of pertinence |

## Real-world impact

The call asks each paper to say its expected real-world impact. Support it with evidence such as a pilot, a user study or a comparison with practice, or say that it is a projection.

## Hybrid intelligence papers

If the system combines data-driven and knowledge-driven parts, evaluate each part and the combination. Show what the symbolic part adds beyond a purely learned model, for example explainability or compliance.

## Threats and limits

State internal, external and construct threats. Say where the evaluation setting limits generalisation.

## Artifacts

The call asks for an Artifact Availability and Reproducibility Statement at submission. Prepare the data and code for it.

## Output

```text
[Type and kind] <type> [RQs] <n> [Baselines or practice compared] yes/no
[Setting and sample described] yes/no [Threats stated] yes/no
[Impact evidence or projection labelled] yes/no
```

## Reverify each cycle

- The evaluation expectations of each paper type.
