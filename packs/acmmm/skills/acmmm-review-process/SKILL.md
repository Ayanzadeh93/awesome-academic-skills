---
name: acmmm-review-process
description: Use when reading ACM Multimedia reviews before any rewrite. Separates a factual error from a preference. Does not draft the response.
---

# ACM Multimedia: review process

Separate a factual error, missing evidence, and a preference. A score without a reason does not get a new experiment.

The 2026 dataset-track page listed a rebuttal. Main-track response rules are on that track's call. Do not assume they match.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://2026.acmmm.org/site/author-instructions.html
- https://www.acm.org/publications/proceedings-template

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from CVPR | The paper is in the wrong format | Rebuild from the call above |
| A claim ACM Multimedia does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[ACM Multimedia review-process] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- ACM Multimedia 2026 main technical track: up to 8 pages plus 2 pages for references, in the traditional ACM double-column template. Dataset papers on that site are 6 pages plus 2 for references. Other tracks differ. Confirm the track.
- The 2026 dataset-track page listed a rebuttal. Main-track response rules are on that track's call. Do not assume they match.
- Demo and video papers on the 2026 page are 2 pages. Do not print a poster unless that track assigned one.
