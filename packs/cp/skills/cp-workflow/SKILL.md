---
name: cp-workflow
description: Use when planning a CP submission cycle from abstract registration to camera-ready, using the 2026 dates (abstract 28 February, paper 7 March, single rebuttal 9 to 12 April, notification 30 April, camera-ready 7 May) as a template. Builds a backward plan. Does not state next year's dates.
---

# CP workflow

## Dates in the 2026 call

All dates are 11pm Anywhere on Earth. Read on 2026-12-14 from https://satlive.org/2026/01/20/cp26-cfp.html. These are the 2026 dates, so confirm the next edition's call.

| Step | 2026 date |
|---|---|
| Submissions open | 1 February |
| Abstract registration, up to 150 words, with track and primary keywords | 28 February |
| Paper submission | 7 March |
| Author rebuttal | 9 to 12 April |
| Final notification | 30 April |
| Camera-ready | 7 May |
| Conference, Lisbon, FLoC | 20 to 23 July |

The call says a technical report dated before 8 March 2026 does not count against a submission if the report is not referenced in it.

## Backward plan from the paper deadline

| Weeks before | Work |
|---|---|
| 10 | Pick the track and paper type. Freeze the claim. Set benchmarks |
| 8 | Run the experiments end to end. Fix solver versions |
| 6 | Full draft in the LIPIcs style, with appendices clearly marked |
| 4 | Related work and limits. Anonymise the self-citations and supplement links |
| 2 | Anonymity sweep and a page-limit audit, since over-length or identifying papers are rejected without review |
| 1 | `cp-submission` audit |
| 0 | Abstract (earlier, at 28 February) and paper in HotCRP |

## During review

Review is double-blind. Keep the anonymous repository reachable. Block 9 to 12 April for the rebuttal. Do not post a version that reveals your identity next to the submission's key content, beyond what the call allows for technical reports.

## After notification

| Outcome | Action |
|---|---|
| Accepted | Apply reviewer points, prepare the LIPIcs camera-ready for 7 May, plan the talk |
| Rejected | Use the reviews, and consider a short version or another venue |

## Output

```text
[Track and type] <track>, <full/short> [Abstract registered with keywords] yes/no
[Anonymity sweep done] yes/no [Rebuttal days free] yes/no
```

## Reverify each cycle

- Every date, because the call gives dates as day/month without a year.
