---
name: aaai-supplementary
description: Use when splitting a AAAI paper from an appendix reviewers may skip. The main file has to carry the claim.
---

# AAAI: supplementary

The main file has to defend the claim if the extra file is never opened.

Stored length note: AAAI-27 instructions: the main PDF may have up to 9 pages, and pages 8 and 9 are only for references. That is 7 pages of content. Ethical statements, if included, sit inside the 7. US Letter, two columns.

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
[AAAI supplementary] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- AAAI-27 instructions: the main PDF may have up to 9 pages, and pages 8 and 9 are only for references. That is 7 pages of content. Ethical statements, if included, sit inside the 7. US Letter, two columns.
- Read the current AAAI author-response rule. Do not import a CVPR one-page PDF.
- Confirm the AAAI poster or demonstration instructions. Do not reuse a CVPR board.
