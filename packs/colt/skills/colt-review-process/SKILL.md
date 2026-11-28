---
name: colt-review-process
description: Use when reading COLT reviews before any rewrite. Separates a factual error from a preference. Does not draft the response.
---

# COLT: review process

Separate a factual error, missing evidence, and a preference. A score without a reason does not get a new experiment.

No response length is stored. Read the current COLT instructions. Do not import a conference rebuttal from ICML.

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
[COLT review-process] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- COLT 2026 call: the main body is limited to 12 PMLR-formatted pages, excluding references. References and appendices have no page limit. Proofs required for the claims must be in the submission. Reviewers judge the main body first, so the main 12 pages have to carry the argument.
- No response length is stored. Read the current COLT instructions. Do not import a conference rebuttal from ICML.
- COLT is a talk conference. Do not prepare a poster unless the program assigns one.
