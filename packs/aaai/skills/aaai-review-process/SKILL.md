---
name: aaai-review-process
description: Use when reading AAAI reviews before any rewrite. Separates a factual error from a preference. Does not draft the response.
---

# AAAI: review process

Separate a factual error, missing evidence, and a preference. A score without a reason does not get a new experiment.

Read the current AAAI author-response rule. Do not import a CVPR one-page PDF.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://aaai.org/conference/aaai/aaai-27/submission-instructions/
- https://aaai.org/conference/aaai/aaai-27/submission-instructions/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from IJCAI | The paper is in the wrong format | Rebuild from the call above |
| A claim AAAI does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[AAAI review-process] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- AAAI-27 instructions: the main PDF may have up to 9 pages, and pages 8 and 9 are only for references. That is 7 pages of content. Ethical statements, if included, sit inside the 7. US Letter, two columns.
- Read the current AAAI author-response rule. Do not import a CVPR one-page PDF.
- Confirm the AAAI poster or demonstration instructions. Do not reuse a CVPR board.
