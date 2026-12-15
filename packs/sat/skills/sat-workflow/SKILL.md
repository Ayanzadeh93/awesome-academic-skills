---
name: sat-workflow
description: Use when planning a SAT submission cycle from abstract to camera-ready, using the revised 2026 dates (abstract 2 March, paper 10 March, rebuttal 13 to 18 April, notification 30 April, camera-ready 14 May) as a template. Builds a backward plan. Does not state next year's dates.
---

# SAT workflow

## Dates in the 2026 call

All AoE. The 2026 page showed the earlier dates struck through, and the revised ones are used here. Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp. These are the 2026 dates, so confirm the next edition's call before planning.

| Step | 2026 date |
|---|---|
| Abstract submission | 2 March |
| Paper submission | 10 March |
| Rebuttal | 13 to 18 April |
| Author notification | 30 April |
| Camera-ready | 14 May |
| Conference, Lisbon, FLoC | 20 to 23 July |

## Backward plan from the paper deadline

| Weeks before | Work |
|---|---|
| 10 | Pick the category. Freeze the claim. Choose benchmarks |
| 8 | Run the experiments once end to end. Fix the solver versions |
| 6 | Full draft in the LIPIcs style. Choose what goes to appendices |
| 4 | Related work, limits, internal review. Tool papers: artifact and manual drafted |
| 2 | Supplement packaged as one file. Self-containment check against the page limit |
| 1 | Audit with `sat-submission` |
| 0 | Submit the PDF and supplement |

The call asks for an abstract earlier than the paper. Register the abstract on time, because the call states both dates.

## While the paper is in review

Review is single-blind, so reviewers can see authors. Keep the supplement and artifact reachable. Block the rebuttal days.

## Presentation and type

The long or short classification affects the duration of your presentation. One author of each accepted paper is expected to present.

## After notification

| Outcome | Action |
|---|---|
| Accepted | Apply reviewer points, prepare LIPIcs camera-ready by the date, plan the talk |
| Rejected | Use the reviews. A short version for a workshop or a longer version for a journal may fit |

## Output

```text
[Category] <type> [Abstract registered] yes/no [Paper submitted] <date>
[Supplement a single file] yes/no [Rebuttal days free] yes/no
```

## Reverify each cycle

- All dates, since the 2026 page showed revised dates.
