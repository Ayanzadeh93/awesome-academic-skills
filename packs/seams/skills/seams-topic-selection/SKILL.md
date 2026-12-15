---
name: seams-topic-selection
description: Use when judging whether a paper belongs at SEAMS, the ACM/IEEE Symposium on Software Engineering for Adaptive and Self-Managing Systems, and whether the full, short or industry paper type fits; or whether ICSE, FSE, ICAC or a journal is better. Does not draft the paper.
---

# SEAMS topic selection

## What the 2027 call is after

SEAMS 2027 is co-located with ICSE in Dublin, on 26 and 27 April 2027. The research track takes papers on the software engineering of adaptive and self-managing systems. Read on 2026-12-10 from https://conf.researchr.org/track/seams-2027/seams-2027-research-track.

## What an adaptive-systems paper is

State what adapts and what drives the adaptation. Typical objects are a feedback loop, such as monitor, analyse, plan and execute, a model that is kept at runtime, a guarantee under uncertainty, a learning component inside a loop, or the engineering process around such systems. A paper that applies machine learning to a static software task, with no adaptation, is better placed at ICSE or FSE.

## Fit tests

1. **Is something adapting?** Name the managed system, the adaptation actions and the trigger.
2. **Is the contribution about engineering?** Say what a developer or an architect gets that they did not have.
3. **Is the evidence appropriate to the paper type?** See the table below.
4. **Do you have an exemplar or a subject?** SEAMS has a tradition of shared artifacts, but this skill read no statement of one in the call.

## Which paper type

| Type | Length | What the call says it is judged on |
|---|---|---|
| Full | 10 pages plus 2 for references | Novelty, relevance, soundness, presentation, verifiability |
| Short | 6 pages plus 1 for references | Novelty, soundness of the research plan, presentation |
| Industry | 4 pages plus 1 for references | Practical relevance, credibility, potential to inform practice and research, presentation |

A short paper is for early ideas and a research plan. An industry paper reports practice.

## Choosing among homes

This is judgment, not a SEAMS statement.

| Paper weight | Natural home |
|---|---|
| Adaptive systems engineering | SEAMS |
| Self-adaptive work with a systems or control focus | ICAC, ACSOS |
| Broad software engineering result | ICSE, FSE |
| Long study | TAAS, TOSEM, JSS |

## Worked judgement calls

**A planner that adapts a robot's behaviour under battery limits.** Fits. Say what is adapted and what guarantee is claimed.

**A new language model for log analysis.** Arguable. Fit only if it drives an adaptation decision.

**A catalogue of adaptation patterns from industrial systems.** Fits as an industry or full paper, depending on the evidence.

## Output

```text
[SEAMS fit] good / arguable / poor
[Paper type] full / short / industry [What adapts] <named>
[Driver of adaptation] <named> [Gap to close] <one item>
```

## Reverify each cycle

- Paper types, page limits and the criteria for each type.
