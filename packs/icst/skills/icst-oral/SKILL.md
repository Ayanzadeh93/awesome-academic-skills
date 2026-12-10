---
name: icst-oral
description: Use when preparing an ICST research talk: one claim for a testing audience, the evidence slide with equal-budget baselines, a live example, and likely questions about subjects, flakiness and threats. Does not state a slot length, which the programme sets.
---

# ICST oral

## What is and is not stated

The 2027 call says at least one author of an accepted paper must register and present, and expects an in-person conference. It does not state talk lengths or a session format. Read the programme and the presenter instructions before you plan.

## An audience of testing and verification researchers

ICST attendees include researchers on test generation, fuzzing, mutation, formal verification, and testing practice, plus industry participants. Open with a failure that people recognise, such as a bug in a widely used system, not with your technique's name.

## Structure

| Part | Aim |
|---|---|
| A failure | One concrete bug or flaky test that motivates the work |
| Why existing tools miss it | The gap, in one picture |
| Idea | One diagram of the technique or study design |
| Evidence | One table or plot on real subjects, with the strongest baseline at equal budget |
| Limits and threats | Where it fails and what could mislead |
| Takeaway | One sentence |

## Show the evidence honestly

Put the number in the slide title. Say the subjects, the budget, the number of repetitions and the test used. If a result depends on a few subjects, say so. If the technique finds real bugs, show one with its report or fix.

## A live demonstration

A short, recorded demonstration of the tool on a real failure often beats an architecture slide. Keep a fallback video in case the machine fails.

## If the paper had a major revision

Do not retell the revision. Show the final result, and if a reviewer's request changed the conclusion, say so plainly.

## Questions to prepare

- Are the baselines configured as the authors recommend?
- How many repetitions, and what is the variance?
- Are the faults real, and who confirmed them?
- Does it generalise beyond these subjects and languages?
- Where is the replication package, and is it archived?

## Rehearse

Time it against the slot you are given and cut until it ends early. Prepare a short version in case the programme tightens.

## Output

```text
[Slot and format] <from programme> [One claim] <sentence>
[Evidence slide] <table or plot> [Demo fallback video] yes/no
[Rehearsed length] <min> [Presenter in San Sebastián] <name>
```

## Reverify each cycle

- Slot lengths, session format and the attendance rule.
