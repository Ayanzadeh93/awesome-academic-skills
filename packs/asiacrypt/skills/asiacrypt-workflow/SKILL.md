---
name: asiacrypt-workflow
description: Use when planning an Asiacrypt submission against the 2026 two-round schedule: one deadline, a first-round notification, a text rebuttal for papers that advance, final notification, then camera-ready and optional artifacts. Plans backwards from the dates. Does not write the paper.
---

# Asiacrypt workflow

## The 2026 schedule

All times are anywhere on earth (AoE). Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/callforpapers.php.

| Date | Milestone |
|---|---|
| 21 May 2026, 11:59pm AoE | Submission deadline |
| 17 Jul 2026 | First-round notification, with review comments |
| 24 Jul 2026 | Rebuttal deadline |
| 14 Aug 2026 | Final notification |
| 14 Sep 2026 | Camera-ready version due |
| 15 Oct 2026 | Artifact submissions (accepted papers; separate call) |
| 30 Nov 2026 | Artifact notification |
| 7 Dec 2026 | Conference begins |

The call describes a "two-round review system with a rebuttal phase". The program committee first selects a subset of submissions for further consideration. Those authors get review comments and are invited to submit a text-based rebuttal letter. In the second round the committee reads the rebuttal and makes the final decision. Submissions not selected in the first round "may be submitted in other conferences after the first round notification date".

## Plan backwards from the deadline

1. Eight weeks before: freeze the theorem statements, the construction and the security model. A paper whose claims move late cannot be checked in the short review window.
2. Six weeks before: first complete draft within the 28-page limit, with references outside it.
3. Four weeks before: a reader outside your subarea reads the introduction only and states the contribution back to you.
4. Two weeks before: anonymity pass, COI list from the policy on the submission page, area choice.
5. One week before: build the PDF with the LNCS class, check fonts and page numbers (see the submission skill).
6. Submission day: upload early. The deadline is a single AoE time.
7. After 17 Jul: if the paper advances, the rebuttal is due in one week. Keep that week clear.

## Decisions to make once

- Post a preprint? The call allows it ("submissions may already be uploaded to preprint servers such as IACR's Cryptology ePrint Archive or arXiv"). Decide before the deadline, not after.
- Which artifact route? Artifacts are for accepted papers, so plan the repository now but do not submit anything with the paper.
- Who presents? Authors of accepted papers must guarantee the paper will be presented at the conference.

## Output

```text
[Deadline in your time zone] <date and time> [Freeze date for claims] <date>
[Rebuttal week reserved] yes/no [Preprint decision] yes/no [Area chosen] <code>
```

## Reverify each cycle

- Every date in the table, and whether the next edition still uses two rounds with a rebuttal.
