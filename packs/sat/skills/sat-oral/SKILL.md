---
name: sat-oral
description: Use when preparing a SAT talk: the long or short classification sets the time, a single presenter attends, and the audience spans solver builders, theorists and application users. Does not state a talk length, which the call does not give.
---

# SAT oral presentation

## What the call states

One author of each accepted paper is expected to present it at the conference. The long or short classification "impacts the duration of the presentation". The call gives no talk length, so read the programme. SAT 2026 ran 20 to 23 July in Lisbon as part of FLoC 2026. Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp.

## Audience

SAT combines theory, solver engineering and applications. Expect a few listeners who know your exact subtopic, and many who know the field. A talk that works for both states the problem in one example and the result in one plot or theorem.

## Structure for a talk of unknown length

| Point | Content |
|---|---|
| Problem | A concrete instance or formula that shows what is hard |
| Idea | The technique, encoding or theorem in one sentence and one picture |
| Evidence | One plot, such as a cactus plot, or one proof sketch |
| Limit | Where it fails and what is not covered |
| Takeaway | One sentence the audience can repeat |

Write the five-point core first, then add time-dependent material.

## By paper type

| Type | Emphasis |
|---|---|
| Theory | Statement, intuition, a key step of the proof |
| Solver or algorithm | The change in the search, and where it wins and loses |
| Encoding or application | The problem, the encoding and what the solver finds |
| Tool | A short live or recorded run, and the manual's first page |

## Slides

Use one formula or small formula per slide with a coloured variable or clause to follow. Show a cactus plot with labelled axes and a legend readable from the back.

## Demo for a tool paper

Record a fallback. Show a tiny instance that finishes in seconds. Put the artifact URL on the last slide.

## Rehearsal

Rehearse to the time given. Prepare for these questions: how it compares with the strongest solver, which families it fails on, whether the answers are certified, and whether it generalises to MaxSAT, QBF or SMT.

## Output

```text
[Slot length] <from programme> [Five-point core] yes/no
[Demo fallback] yes/no/n.a. [Artifact URL on last slide] yes/no/n.a.
[Rehearsal to time] yes/no
```

## Reverify each cycle

- The programme's presentation lengths for long, short and tool papers.
