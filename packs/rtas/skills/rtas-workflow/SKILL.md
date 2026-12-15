---
name: rtas-workflow
description: Use when planning an RTAS submission cycle with the 2027 dates as a template: firm deadline 5 November 2026, rebuttal 11-15 January, notification 28 January, camera-ready 30 March, conference 17-20 May. Builds a backward plan. Does not state next edition's dates.
---

# RTAS workflow

## Dates on the 2027 pages

All times are UTC-12, "Anywhere on Earth". Read on 2026-12-15 from https://2027.rtas.org/cfp/ and https://2027.rtas.org/submission/.

| Step | Date |
|---|---|
| Submission deadline (firm) | Thursday 5 November 2026, 11:59 PM AoE |
| Author response period | Monday 11 to Friday 15 January 2027 |
| Author notification (tentative) | Thursday 28 January 2027 |
| BP (Brief Presentation) submission deadline | Thursday 11 February 2027 |
| AE (Artifact Evaluation) submission deadline | Thursday 18 February 2027 |
| Camera-ready | Tuesday 30 March 2027 |
| Conference, Boulder, CPS-IoT Week | Tuesday 17 to Friday 20 May 2027 |

The submission page says the deadline "is firm. Late submissions will not be accepted under any circumstances, and the deadline will not be extended." The pages do not define what the BP deadline is for.

## Backward plan from the firm deadline

| Weeks before | Work |
|---|---|
| 12 | Choose the track. State the timing property and the claim. Fix the evaluation |
| 9 | Run the experiments on a real implementation or the case study. Complete the analysis for a Track 2 paper |
| 6 | Draft in `\documentclass[10pt, conference]{IEEEtran}`, 11 pages of technical content |
| 4 | Related work, the lessons learned or the motivating real-system example, and the anonymisation pass |
| 2 | Internal read by someone outside the project. Check every reference |
| 1 | `rtas-submission` audit. Prepare the supplementary ZIP or PDF |
| 0 | Submit on HotCRP. Enter an ORCID iD for each author |

## During review

The review is double-anonymous. A two-round process may be used if submissions exceed the committee's capacity. Keep the rebuttal window, 11 to 15 January, free.

## After notification

| Outcome | Action |
|---|---|
| Accepted | Camera-ready by 30 March, up to 12 pages of technical content. Decide on artifact evaluation by 18 February. Plan at least one in-person presenter |
| Rejected after round one | Early notice with the first-round reviews. Decisions are final and these papers do not enter the rebuttal |
| Rejected | Use the reviews |

## Output

```text
[Submission] 5 Nov 2026 [Rebuttal window free] yes/no [Track fixed] yes/no
[AE decision date] 18 Feb 2027 [Camera-ready date known] yes/no
```

## Reverify each cycle

- Every date, the firmness of the deadline and whether a two-round process is announced.
