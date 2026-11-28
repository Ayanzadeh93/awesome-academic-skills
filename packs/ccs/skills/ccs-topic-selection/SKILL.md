---
name: ccs-topic-selection
description: Use when deciding whether a paper belongs at CCS rather than IEEE S&P, USENIX Security, and NDSS. Tests the claim against what CCS reviews. Does not audit the PDF.
---

# CCS: topic selection

Use this before a draft exists. The PDF audit is `ccs-submission`.

The claim needs an adversary, a defense, a measurement of a real system, or a proof about security or privacy. A performance paper with no security claim belongs at a systems venue.

If the claim fails, name the other venue and stop.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://www.sigsac.org/
- https://www.acm.org/publications/proceedings-template

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from IEEE S&P | The paper is in the wrong format | Rebuild from the call above |
| A claim CCS does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[CCS topic-selection] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current ACM CCS call before counting pages.
- Read the current CCS rebuttal instructions. Do not import a USENIX Security or CVPR rule.
- Confirm the CCS poster or demo instructions. No board size is stored.
