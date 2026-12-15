---
name: rtas-review-process
description: Use when anticipating RTAS reviews: double-anonymous review under the TCRTS transparency policy, a possible two-round process with two first-round reviews, reviewers possibly drawn from the authors, and the rebuttal rules. The pages give no review form. Does not predict scores.
---

# RTAS review process

## What the 2027 pages state

- Review is double-anonymous, "conducted in accordance with the IEEE TCRTS Transparency Policy and Guidelines for Reviewers (including reviewers' use of AI tools)". This skill has not read those documents.
- "If the number of submissions exceeds the program committee's reviewing capacity, we may use a two-round review process." In round one each paper receives two reviews. Papers advancing get additional reviews, and their authors may respond during the rebuttal phase. Papers that do not advance "will be rejected, and their authors will be notified early with the first-round reviews. These decisions are final; these papers do not enter the rebuttal phase." Authors and reviewers are informed before review begins if this is used.
- "The program chairs may also recruit additional reviewers from among the authors to assist with the first-round review, as described in the IEEE TCRTS Transparency Policy."
- Chairs may desk-reject, without review, a submission that violates format, page limits, anonymity or the AI policy.
- The chairs "reserve the right to adjust the review process as needed to ensure high-quality and timely reviews".

Read on 2026-12-15 from https://2027.rtas.org/submission/ and https://2027.rtas.org/cfp/.

## What the pages do not state

The pages give no scoring scale, number of reviews in the single-round case, review form or discussion procedure. Do not assume them.

## What a reviewer can be expected to check

The call defines scope and the two track requirements. A reasonable reading is:

| Question | Where answered |
|---|---|
| Does the paper consider a timing property explicitly? | Introduction and the timing properties section |
| Does it show how it advances systems with timing requirements? | Contribution list and discussion |
| Track 1: real implementation or case study, with lessons? | Evaluation |
| Track 2: real-system motivation, assumptions that reflect actual needs, experiments? | Motivation and evaluation |
| Is it original and anonymous? | Related work and the anonymity pass |

This table is advice drawn from the call, not a published rubric.

## Consequences for the authors

If the process has two rounds, the first-round read is by two reviewers, so the first pages must make the timing claim obvious. Write the introduction so that a reviewer outside your subfield can see the property, the guarantee and the evidence.

## Output

```text
[Timing property visible on page 1] yes/no [Track requirement visible] yes/no
[Anonymity pass done] yes/no
```

## Reverify each cycle

- Whether a two-round process is announced, and the TCRTS policies.
