---
name: icsa-topic-selection
description: Use when judging whether a paper belongs at ICSA, the IEEE International Conference on Software Architecture, against the 2027 theme and the technical papers track, and whether ICSE, FSE, ECSA or a journal fits better. Does not draft the paper.
---

# ICSA topic selection

## What the 2027 call is after

ICSA 2027 is held in Sydney, Australia, at Rydges World Square and UTS. Its theme is "The Enduring Role of Software Architecture in an Evolving Landscape". The technical papers track takes research on software architecture, and the call asks for verifiability and transparency alongside novelty, relevance, rigor and presentation. Read on 2026-12-10 from https://conf.researchr.org/track/icsa-2027/icsa-2027-papers.

The conference page I read said "Dates to be announced", so check the dates yourself before you plan travel.

## What a software architecture paper is

State what architectural object you study: a decision, a style or pattern, a quality attribute trade-off, an architecture description, a recovered or erosion-prone structure, or an architecture practice. A paper about code quality with no architectural claim is better placed at ICSE, FSE or ICSME.

## Fit tests

1. **Is the contribution architectural?** Name the architectural element, decision or view it changes.
2. **Does it connect to the theme?** Architecture for AI-enabled systems, architecture in an evolving landscape, sustainability and long-lived systems are natural fits. The theme is not a hard filter, and the call does not say it is.
3. **Is the evidence checkable?** The call asks for verifiability and transparency, so plan an artifact.
4. **Does it fit in 10 pages?** That limit includes figures, tables and appendices.

## Which kind of paper

| Your paper | Venue note |
|---|---|
| Technical research paper | The technical papers track, which is the double-anonymous one |
| Rejected paper with strong potential | The call says such papers may be invited to submit a short paper or a poster for the companion proceedings |
| Artifacts of an accepted paper | The Artifacts Evaluation track, after acceptance |

The call describes other tracks that this skill does not cover. Read their pages if your work is an industry report, a new idea or a tool.

## Choosing among homes

This is judgment, not an ICSA statement.

| Paper weight | Natural home |
|---|---|
| Architecture research with rigorous evidence | ICSA |
| European architecture community | ECSA |
| Broad software engineering result | ICSE, FSE |
| Long empirical study | EMSE, TSE, JSS |

## Worked judgement calls

**An empirical study of how microservice teams record decisions.** Fits, if the architectural decision is the object of study.

**A tool that detects dependency cycles in code.** Arguable. Say what architectural claim follows from a cycle.

**A new language-model pipeline for code generation.** Poor fit unless you can state an architectural contribution.

## Output

```text
[ICSA fit] good / arguable / poor
[Architectural object] <decision / style / view / quality attribute / practice>
[Theme link] <one sentence or none> [Artifact plan] yes/no
[Gap to close] <one item>
```

## Reverify each cycle

- The conference dates, the theme and the track list.
