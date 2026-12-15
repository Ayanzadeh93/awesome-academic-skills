---
name: disc-workflow
description: Use when planning a DISC submission cycle with the 2026 dates as a template: registration 27 May, submission 1 June, rebuttal 21-25 July, notification 5 August, camera-ready 19 August. Builds a backward plan. Does not state next edition's dates.
---

# DISC workflow

## Dates on the 2026 call

Deadlines on the call are at 23:59 AoE. Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/.

| Step | Date |
|---|---|
| Workshop and tutorial proposals | 30 April 2026 |
| Paper registration | 27 May 2026 |
| Submission deadline | 1 June 2026 |
| Rebuttal phase | 21 to 25 July 2026 |
| Notification | 5 August 2026 |
| Camera-ready | 19 August 2026 |
| Main conference, Rome | 10 to 12 November 2026 |
| Workshops and conference | 9 to 13 November 2026 |

The call does not say what paper registration requires. Open the HotCRP site (https://disc26.hotcrp.com for 2026) early and read the form.

## Backward plan from the submission deadline

| Weeks before | Work |
|---|---|
| 12 | Fix the model, the claims and the theorem statements. Decide regular paper or brief announcement |
| 9 | Complete the proofs of every central claim. Run any experiments the claims rely on |
| 6 | Draft in `lipics-v2021` with the `anonymous` option. Make the first 15 pages carry the merits |
| 4 | Related work, third-person self-references, AI disclosure if needed |
| 2 | Internal reading by someone outside the project. Check every reference |
| 1 | `disc-submission` audit. Register the paper |
| 0 | Submit the PDF on HotCRP. Enter author contact data and conflicts in the metadata |

## During review

The review is relaxed double-blind. Posting to arXiv and giving talks are allowed. Authors may be asked to review one non-conflicted submission, so keep time free.

## After notification

| Outcome | Action |
|---|---|
| Accepted regular paper | Camera-ready in LIPIcs, 15 pages excluding references, due 19 August. Plan one presenter with full registration |
| Accepted brief announcement | Five pages including everything. The title starts "Brief Announcement: " |
| Invited as brief announcement | Decide whether to accept the shorter form |
| Rejected | Use the reviews. The call says decisions are final |

## Output

```text
[Registration] <date> [Submission] <date> [Rebuttal window kept free] yes/no
[Camera-ready date known] yes/no [Reviewing time reserved] yes/no
```

## Reverify each cycle

- Every date, the rebuttal window and the HotCRP address on the next call.
