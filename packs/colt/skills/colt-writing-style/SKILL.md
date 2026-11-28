---
name: colt-writing-style
description: Use when revising sentences for a COLT reviewer. Puts the claim on the first page. Does not count pages.
---

# COLT: writing style

Lead with the claim this venue reviews. The claim is a theoretical result about learning. An empirical benchmark with no theorem is an ICML or NeurIPS paper. Experiments may support the theory. They do not replace the proof.

Do not open with a history of the field. A number in the prose needs a table, a theorem, or a stated source. The page count belongs to `colt-submission`.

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
[COLT writing-style] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- COLT 2026 call: the main body is limited to 12 PMLR-formatted pages, excluding references. References and appendices have no page limit. Proofs required for the claims must be in the submission. Reviewers judge the main body first, so the main 12 pages have to carry the argument.
- No response length is stored. Read the current COLT instructions. Do not import a conference rebuttal from ICML.
- COLT is a talk conference. Do not prepare a poster unless the program assigns one.
