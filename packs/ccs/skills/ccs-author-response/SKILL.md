---
name: ccs-author-response
description: Use when CCS has opened an author response or revision. Stays inside the posted limit and does not add a new claim.
---

# CCS: author response

Read the current CCS rebuttal instructions. Do not import a USENIX Security or CVPR rule.

Put the evidence you already have in the response. Stay anonymous if the paper was. Do not add a contribution the submitted paper did not make.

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
[CCS author-response] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current ACM CCS call before counting pages.
- Read the current CCS rebuttal instructions. Do not import a USENIX Security or CVPR rule.
- Confirm the CCS poster or demo instructions. No board size is stored.
