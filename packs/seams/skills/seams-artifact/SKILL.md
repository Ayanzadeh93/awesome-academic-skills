---
name: seams-artifact
description: Use when planning an artifact for SEAMS: the separate artifact track with badges, what the research call states and what it leaves to the artifact page, plus the archive and README basics for adaptive systems. Does not state badge names or dates, which this call text did not give.
---

# SEAMS artifact

## What the 2027 call states

Artifacts go to a separate artifact track, which awards badges. The research track page this skill read does not give the badge names, the deadlines or the criteria, so read the artifact track page on conf.researchr.org when it is posted. Read on 2026-12-10.

Distinguished papers are invited to a special issue of the journal TAAS. Papers are published in the IEEE and ACM digital libraries.

## What to prepare regardless

Any artifact track asks for the same basics.

| Need | Detail |
|---|---|
| Archive | A repository that gives a persistent identifier, with the version that matches the paper |
| Licence | A file stating the terms |
| README | Purpose, what is in the artifact, how to run it, how it maps to the paper's results |
| Environment | Pinned versions, ideally a container tested on a clean machine |
| Data | Every dataset you can share, and a clear note on what you cannot |
| Cost | A low-cost way to exercise it, such as a short scenario or a small model |

## Adaptive systems make artifacts harder

An adaptive system depends on its environment, so record the scenarios or traces, the seeds and the managed system version. If a result depends on a simulator, include the simulator or its exact version. If a run takes hours, offer a short run and say what the long run adds.

## Learning-based components

Record the model, the data, the training protocol and the checkpoint. If you cannot share the data, say so and provide what lets a reviewer check the claim anyway.

## Language models

If a language model is in the loop, record the name, version, date, prompts and settings. Provide recorded outputs for the reported runs where the licence allows.

## Plan the timing

Camera-ready is 29 January 2027. Archive the version of the artifact at that time, so the identifier can go in the final paper.

## Output

```text
[Artifact page read] yes/no [Archive and id] <service, id>
[README maps to paper results] yes/no [Clean-machine run] yes/no
[Short run available] yes/no
```

## Reverify each cycle

- Badge names, dates and criteria on the artifact track page.
