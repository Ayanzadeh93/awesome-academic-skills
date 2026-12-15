---
name: asiacrypt-author-response
description: Use when writing the Asiacrypt rebuttal after the first-round notification: a text-based letter invited only for submissions that advance, due one week after the review comments, answering reviewer questions on correctness, novelty and clarity. The call gives no length limit. Does not decide the outcome.
---

# Asiacrypt author response

## What the 2026 call states

The program committee "selects a subset of submissions for further consideration in the second round, and the authors receive the first round notification with review comments. The authors of the selected submissions are invited to submit a text-based rebuttal letter to the review comments. In the second round, the program committee further reviews the selected submissions by taking into account their rebuttal letter, and makes the final decision of acceptance or rejection."

Dates for 2026: first-round notification 17 July, rebuttal deadline 24 July, final notification 14 August (read on 2026-12-15 from https://asiacrypt.iacr.org/2026/callforpapers.php). The call states no length limit and no rule about linking to new material. Check the instructions in the notification email before you write.

Authors whose paper was not selected get the review comments and "may be submitted in other conferences after the first round notification date". There is nothing to submit to Asiacrypt in that case.

## A week plan

1. Day 1: read each review twice. List every question and every claimed error.
2. Day 2: for each claimed error, check it against the paper and the proof. If it is a real bug, say so and give the fix.
3. Days 3 to 5: draft the letter, answering in the order of the reviews.
4. Day 6: ask a colleague who has not seen the paper to read the letter against the reviews.
5. Day 7: submit before the deadline AoE.

## Structure

| Part | Content |
|---|---|
| One-paragraph summary | The main points the reviews raised and what you did |
| Per review, per point | Quote the concern briefly, answer, say what changes in the paper |
| Bugs or gaps | State plainly, give the corrected statement or proof sketch |
| Misunderstandings | Point to the precise definition or theorem, not a restatement |

## Pitfalls

- Arguing tone instead of content.
- Promising a new result you cannot supply in the final version, since the published paper is expected to match the submission closely.
- Ignoring the shortest review.

## Output

```text
[Every reviewer point answered] yes/no [Bugs acknowledged with fixes] yes/no/n.a.
[Promises limited to what the camera-ready can hold] yes/no [Sent before the deadline] yes/no
```

## Reverify each cycle

- The rebuttal paragraph, its dates and any length rule in the notification email.
