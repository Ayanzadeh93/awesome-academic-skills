---
name: alenex-artifact
description: Use when preparing ALENEX artifact evaluation: voluntary evaluation for accepted papers, a September submission and October notification in 2025, a separate committee, SIAM availability and reproducibility badges, and the effect on journal invitations. Does not package code.
---

# ALENEX artifact evaluation

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ALENEX26 (2026 edition).

- "We encourage authors of accepted papers to submit their artifacts (e.g. code and data) for Artifact Evaluation (AE)."
- Dates in 2025: artifact submission 6 September, notification 8 October ("A separate committee will examine the artifacts").
- "Participation in artifact evaluation is not mandatory and will not influence paper acceptance. However, AE results will be considered when inviting top papers for journal publication."
- "Papers that pass Artifact Evaluation will be awarded SIAM badges for availability and reproducibility, which will be printed directly on the papers." Participation is not made public except for papers that receive badges.
- The call states no packaging format, so follow the AE instructions sent after acceptance.

## Prepare (advice)

| Item | Aim |
|---|---|
| Archive | Code and data with a persistent identifier |
| README | Setup, expected outputs, which table or figure each script produces |
| Environment | Container or exact versions |
| Runtime | State how long the full and a small run take |
| Hardware | State any special machine needed |

## Output

```text
[AE planned] yes/no [Archive with persistent identifier] yes/no [README maps scripts to figures] yes/no [Submission date] <date>
```

## Reverify each cycle

- The AE paragraph and the dates after notification.
