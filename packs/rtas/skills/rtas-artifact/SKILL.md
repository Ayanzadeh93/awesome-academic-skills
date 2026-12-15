---
name: rtas-artifact
description: Use when deciding on the optional RTAS artifact evaluation for an accepted paper: deadline 18 February 2027, a repeatability package, anonymous GitHub repositories suggested. The pages describe no criteria, badges or committee, so this is limited advice. Does not invent a badge.
---

# RTAS artifact

## What the 2027 pages state

The call says "there will be an optional Artifact Evaluation process for accepted papers that assesses the reproducibility of the work. Authors are strongly encouraged to submit a repeatability package. GitHub supports the creation of anonymous repositories for conference evaluation." The dates list an AE submission deadline of Thursday 18 February 2027, after notification (28 January, tentative) and before camera-ready (30 March). Read on 2026-12-15 from https://2027.rtas.org/cfp/ and https://2027.rtas.org/submission/. The artifact-evaluation page held only the sentence "This is the artifact evaluation page." The pages give no criteria, no badge names, no committee, no submission form and no review process. Follow the page when it is filled in.

## Decision

| Situation | Action |
|---|---|
| The paper is accepted and has code or data | Submit a package by 18 February |
| The result depends on special hardware | Describe how a repeater can check the analysis part, and what the hardware does |
| The paper is rejected | AE applies to accepted papers only |
| No code or data exists | AE adds little |

## Package contents

This is advice. The pages give no format.

- A README that goes from a clean machine to the first reproduced figure.
- The exact platform, kernel and configuration used for timing.
- Task sets, traces and seeds.
- Scripts that regenerate each table and figure.
- Pinned versions and a container or build file where possible.
- A licence.
- The expected result with a tolerance, given that timing varies between machines.

## Anonymity

The AE phase happens after acceptance. The call mentions anonymous GitHub repositories "for conference evaluation", so assume reviewers may expect an anonymous link. Do not rely on that, and check the AE page for the identity rule.

## Timing

The AE deadline is a week after the brief presentation deadline and about six weeks before camera-ready. Prepare the package while you revise the paper.

## Output

```text
[AE page lists criteria] yes/no [Package ready by 18 Feb] yes/no [Clean-machine run] yes/no
[Platform documented] yes/no [Anonymous repository if requested] yes/no
```

## Reverify each cycle

- The AE page, its criteria and its deadline.
