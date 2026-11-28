---
name: colt-artifact
description: Use when preparing a COLT review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF.
---

# COLT: artifact

No public author URL in the review copy unless the call allows it. Name a license before the paper promises a release. Use the shared datasets skill if the artifact contains data.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://learningtheory.org/colt2026/cfp.html
- https://learningtheory.org/colt2026/cfp.html

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from NeurIPS | The paper is in the wrong format | Rebuild from the call above |
| A claim COLT does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[COLT artifact] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- COLT 2026 call: the main body is limited to 12 PMLR-formatted pages, excluding references. References and appendices have no page limit. Proofs required for the claims must be in the submission. Reviewers judge the main body first, so the main 12 pages have to carry the argument.
- No response length is stored. Read the current COLT instructions. Do not import a conference rebuttal from ICML.
- COLT is a talk conference. Do not prepare a poster unless the program assigns one.
