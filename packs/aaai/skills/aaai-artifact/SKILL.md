---
name: aaai-artifact
description: Use when preparing a AAAI review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF.
---

# AAAI: artifact

No public author URL in the review copy unless the call allows it. Name a license before the paper promises a release. Use the shared datasets skill if the artifact contains data.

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
[AAAI artifact] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- AAAI-27 instructions: the main PDF may have up to 9 pages, and pages 8 and 9 are only for references. That is 7 pages of content. Ethical statements, if included, sit inside the 7. US Letter, two columns.
- Read the current AAAI author-response rule. Do not import a CVPR one-page PDF.
- Confirm the AAAI poster or demonstration instructions. Do not reuse a CVPR board.
