---
name: ccs-related-work
description: Use when writing CCS related work. Keeps IEEE S&P, USENIX Security, and NDSS and third-person self-citation while the review copy is anonymous. Does not anonymize the bibliography unless the call says to.
---

# CCS: related work

Search CCS, then IEEE S&P, USENIX Security, and NDSS. Keep a paper only if you can say what it does not do.

While the copy is anonymous, cite the authors' own papers in the third person. Do not replace the bibliography with Anonymous unless the call says to. Use the shared literature skill for the reading list.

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
[CCS related-work] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current ACM CCS call before counting pages.
- Read the current CCS rebuttal instructions. Do not import a USENIX Security or CVPR rule.
- Confirm the CCS poster or demo instructions. No board size is stored.
