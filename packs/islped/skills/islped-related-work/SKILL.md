---
name: islped-related-work
description: Use when writing related work for an ISLPED submission under double-blind review: anonymous submission, comparison with prior low-power techniques at matched operating points and the conflict definitions that bear on author lists. Does not search the literature.
---

# ISLPED related work

## What the 2026 call states

The call says "Review: Double-blind — submissions must be anonymous", and defines conflicts between reviewers and authors: advisor and advisee "forever", family "forever", collaboration in the last 4 years (joint research, co-authored papers or direct personal funding, but not tutorials), the same institution now or in the last 4 years, and any relationship that prevents objectivity. Authors with doubts consult the program committee chairs. Read on 2026-12-15 from https://islped.org/2026/call-for-papers/. The call does not say how to cite your own earlier work. Use the third person and keep the reference, which is advice.

## What to cover

| Item | Why |
|---|---|
| The best prior technique for the same bottleneck | Novelty is judged against it |
| The operating point of each prior result | A saving at a different voltage or node is not comparable |
| Silicon versus simulated prior results | Different levels of evidence |
| Tools and flows you compared against | The EDA track judges against baselines |
| Your own earlier work | Third person, with the difference stated |

## Pitfalls

- Comparing against a prior result quoted at a different node or voltage without scaling.
- Listing prior work without saying what it costs in area or accuracy.
- A claim of "first" that an earlier ISLPED paper refutes.
- A conflict list that misses the 4-year collaboration rule.

## Output

```text
[Closest prior technique per claim] yes/no [Operating points matched] yes/no [Own work third person] yes/no [Conflict list uses the 4-year rules] yes/no
```

## Reverify each cycle

- The conflict-of-interest definitions and the anonymity line.
