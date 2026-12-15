---
name: itcs-workflow
description: Use when planning an ITCS submission cycle with the 2027 dates as a template: abstract 2 September 2026, paper 4 September, notification 6 November, conference 12-15 January 2027. Builds a backward plan. Does not state a camera-ready date, which the page does not give.
---

# ITCS workflow

## Dates on the 2027 page

Read on 2026-12-15 from https://itcs-conf.org/. The page gives the times as written.

| Step | Date |
|---|---|
| Abstract submission | 2 September 2026, 04:59pm PDT |
| Submission | 4 September 2026, 04:59pm PDT |
| Notification to authors | 6 November 2026 |
| Conference, Simons Institute, UC Berkeley | 12 to 15 January 2027 |

The page says submissions close "by the above strict deadlines". It gives no camera-ready date, no author-response dates and no registration deadline for 2027. The submission server linked from the page is a HotCRP site (https://itcs2027.hotcrp.com). Leftover text on the page, such as a 2022 hotel deadline and a talk day of 1 February, belongs to earlier editions and is ignored.

## Backward plan from the abstract deadline

| Weeks before | Work |
|---|---|
| 12 | Fix the theorem statements and the message for the theory community |
| 9 | Complete the proofs of all central claims |
| 6 | Draft: single column, at least 11 point. Write the first 10 pages as a self-contained presentation of the merits |
| 4 | Anonymise the front matter. Prepare the COI declaration. Decide on arXiv, ECCC or ePrint posting |
| 2 | Read-through by someone outside your subarea. Check every reference |
| 1 | `itcs-submission` audit. Submit the abstract |
| 0 | Submit the paper by 4 September. Enter authors and institutions separately on the site |

## During review

Review is lightweight double-blind. Posting to arXiv, ECCC or IACR is encouraged. Submissions are confidential. A journal submission may run in parallel, but another archival conference may not.

## After notification

| Outcome | Action |
|---|---|
| Accepted | Prepare the LIPIcs version, post the full version with proofs before the conference, register at least one author to present in person and prepare the 20 to 25 minute recorded talk |
| Rejected | Use the reviews. The page describes no appeal |

## Output

```text
[Abstract] <date> [Paper] <date> [Camera-ready date known] yes/no (not on the page)
[In-person presenter planned] yes/no [Full version online plan] yes/no
```

## Reverify each cycle

- Every date, the submission-server link and the camera-ready instructions.
