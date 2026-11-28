---
name: ccs-submission
description: Use when auditing a CCS PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper.
---

# CCS: submission

The claim needs an adversary, a defense, a measurement of a real system, or a proof about security or privacy. A performance paper with no security claim belongs at a systems venue.

Format: The template named on that year's CCS call. Recent years use ACM sigconf. Do not assume it.

Length: No page limit is stored. Open the current ACM CCS call before counting pages.

Anonymity: Treat the review copy as double-anonymous unless the current call says otherwise. Remove names, affiliations, acknowledgements, and identifying repository URLs.

Count pages in a viewer. A text extraction cannot see the cap.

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
[CCS submission] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current ACM CCS call before counting pages.
- Read the current CCS rebuttal instructions. Do not import a USENIX Security or CVPR rule.
- Confirm the CCS poster or demo instructions. No board size is stored.
