---
name: ppsn-workflow
description: Use when planning a PPSN submission cycle with the 2026 dates as a template: paper 18 April after an extension from 28 March, reviews due 20 May, notification 27 May, camera-ready 12 June. Builds a backward plan. Does not state next edition's dates.
---

# PPSN workflow

## Dates on the 2026 page

All deadlines are at the end of the day, AoE. The page showed the original dates and the extended dates together. The later values are the revised ones. Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/. The page also says submissions closed on 18 April 2026.

| Step | Original | Revised |
|---|---|---|
| Paper submission | 28 March 2026 | 18 April 2026 |
| Paper reviews due | 11 May 2026 | 20 May 2026 |
| Notification of acceptance | 22 May 2026 | 27 May 2026 |
| Camera-ready | 12 June 2026 | 12 June 2026 |
| Conference, Trento | 29 August to 2 September 2026 | |

Confirm the next edition's dates on its site, since an extension may happen again and may not.

## Backward plan from the paper deadline

| Weeks before | Work |
|---|---|
| 10 | Freeze the claim. Define algorithms, benchmarks and budgets |
| 8 | Run the experiments with repeated trials and seeds |
| 6 | Draft in Springer LNCS, 14 pages excluding references |
| 4 | Related work, limits, statistics. Package supplementary material in a repository |
| 2 | Page audit. Check the references |
| 1 | `ppsn-submission` audit |
| 0 | Submit the PDF in the portal |

## During review

Review is single-blind, so reviewers know the authors. The Springer licence to publish allows posting only the submitted manuscript as a preprint, and after publication a link to the Version of Record must be given. Keep that in mind if you put the work on arXiv.

## After notification

| Outcome | Action |
|---|---|
| Accepted | Apply reviewer comments, prepare the camera-ready for 12 June, register, and prepare a poster |
| Rejected | Use the reviews. A workshop or another venue may fit |

All accepted papers are presented in poster sessions, so plan the poster as part of the schedule.

## Output

```text
[Paper] <date> [Experiments with repeats and seeds] yes/no
[Supplementary material hosted separately] yes/no [Camera-ready date known] yes/no
```

## Reverify each cycle

- Every date and any extension.
