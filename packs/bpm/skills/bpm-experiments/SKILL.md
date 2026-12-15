---
name: bpm-experiments
description: Use when designing or auditing the evaluation of a BPM paper: the Engineering track's rigorous and reproducible empirical evaluation with threats to validity, Foundations papers where empirical evaluation is optional, and Management studies with their own methods. Does not run studies.
---

# BPM experiments and evaluation

## What each track asks

- Track I Foundations: empirical evaluation is not mandatory. Determining factors are technical quality (sound formalisation, rigorous method, clear problem and positioning, convincing argumentation) and whether the foundations open new ways to model, analyse and improve BPM systems.
- Track II Engineering: all papers must include rigorous and reproducible empirical evaluations that demonstrate the merits of the artifact, with a self-critical discussion of limitations and threats to validity. Reproducibility includes making data, code and other relevant aspects of the evaluation available.
- Track III Management: the study may be case study research, action research, experiments, focus groups, surveys or design science. It is evaluated by management and information systems standards, including rigorous use of the method and, where possible, applicability and efficacy of the results.

Read on 2026-12-14 from https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/.

## Track II checklist

| Item | Record |
|---|---|
| Research questions | What the evaluation tests |
| Event logs and datasets | Source, size, domain, preprocessing, licence, selection rule |
| Baselines | Methods, tools and versions, parameters and how they were chosen |
| Metrics | Definitions and why they fit the task |
| Setup | Hardware, time limits, number of runs, seeds |
| Statistics | Tests or intervals for comparisons where results vary |
| Qualitative evidence | Practitioner feedback or a case, if the claim is about usefulness |
| Threats | Internal, external and construct validity, stated plainly |

Use real and, where possible, publicly available logs. If you use synthetic logs, say how they were generated and how realistic they are.

## Track III checklist

State the design: sampling, instruments, data collection, analysis, coding procedure, ethics approval. Link the interview protocol or questionnaire, as the open-science section asks for those artifacts.

## Track I checklist

If you add an experiment, it should serve the claim, for example to show that an algorithm scales. State complexity results and proofs, and keep the empirical part short.

## Report failures

Report where the approach does worse than a baseline and why. The Engineering track expects self-critical discussion.

## Output

```text
[Track] <track> [Research questions] <n> [Datasets with source and licence] yes/no/n.a.
[Baselines with versions] yes/no/n.a. [Threats to validity stated] yes/no
[Data, code or instruments linked in the manuscript] yes/no
```

## Reverify each cycle

- The evaluation criteria of each track.
