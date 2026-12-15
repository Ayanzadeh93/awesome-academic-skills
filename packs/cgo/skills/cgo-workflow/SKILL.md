---
name: cgo-workflow
description: Use when planning the CGO 2027 cycle across its two rounds, the possible outcomes of round one including an invitation to revise, and the artifact-evaluation dates. Builds a plan for each round. Does not state a camera-ready date, which the pages read do not give.
---

# CGO workflow

## Dates the 2027 pages state

All AoE where stated. Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers and https://2027.cgo.org/track/cgo-2027-artifact-evaluation.

| Round | Paper | Rebuttal | Notification |
|---|---|---|---|
| R1 | 11 June 2026 | 21 to 23 July 2026 | 3 August 2026 |
| R2 | 10 September 2026 | 27 to 29 October 2026 | 9 November 2026 |

| Artifact round | Submission | Clarification | Notification |
|---|---|---|---|
| R1 | 1 September 2026 | 5 to 9 October 2026 | 18 October 2026 (updated) |
| R2 | 16 November 2026 | 10 to 12 December 2026 | 18 December 2026 |

Conference: 20 to 24 March 2027, Salt Lake City. The pages read give no camera-ready deadline, so use the acceptance instructions.

## How the two rounds work

Papers in R1 can be directly accepted, conditionally accepted, rejected or invited to submit a revised version to R2. Papers rejected in R1 may not be submitted to R2. For invited papers, authors get a list of revisions to act on, and the call says every effort is made to have the same reviewers assess the revision. If a revised paper is rejected, a further revision in a later round is treated as a new submission. Fresh R2 submissions use "new R2 submissions" in HotCRP, and invited revisions use "new R1-revision submissions".

## Backward plan from a paper deadline

| Weeks before | Work |
|---|---|
| 10 | Choose the type. Freeze the claim, benchmarks and baselines |
| 8 | Run the experiments end to end. Pin versions |
| 6 | Draft in `acmart` with `sigplan,screen,review,anonymous` |
| 4 | Related work, limits. Package the supplement. Get ORCIDs for all authors |
| 2 | Anonymity and page audit. Conflicts entered |
| 1 | `cgo-submission` audit |
| 0 | Submit. You can resubmit before the deadline, and the last version is reviewed |

## Choosing R1 or R2

R1 gives a possible revision path. A paper submitted to R2 gets one chance, since there is no later round in that cycle. Submit when the paper is ready, not to use up a round.

## Artifacts

An artifact for an accepted paper can be submitted for evaluation within one week of acceptance, per the call. Tool papers need it for final acceptance. Say at paper submission whether you plan to submit one.

## Output

```text
[Type] <type> [Round] R1 / R2 / R1-revision [ORCIDs for all authors] yes/no
[Artifact plan stated at submission] yes/no/n.a. [Rebuttal days free] yes/no
```

## Reverify each cycle

- Every date, the round rules and the artifact deadlines.
