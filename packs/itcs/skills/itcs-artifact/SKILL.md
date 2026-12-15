---
name: itcs-artifact
description: Use when an ITCS paper has code or computed data and you ask whether an artifact track exists. The 2027 page describes none, so this covers posting code with the full version and the anonymity of links. Does not invent a badge.
---

# ITCS artifact

## What the page says

The 2027 page describes no artifact evaluation, no badges and no code-submission step. It asks for proofs and a full version posted online. Read on 2026-12-15 from https://itcs-conf.org/. If the submission site offers an artifact field, follow its instructions.

## Choices

| Situation | Action |
|---|---|
| A pure theory paper | No artifact is needed |
| A proof depends on a computation | Describe it in the paper, and post the code with the full version |
| An experiment supports a model | Describe the setting in the paper, and post the code after acceptance |
| The code names the authors | Do not link it in the anonymous PDF |

## Anonymity

The review is lightweight double-blind. Names, affiliations and email addresses should not appear at the beginning or in the body of the submission. Posting the paper on arXiv, ECCC or IACR is encouraged, and the page does not forbid posting code. Even so, keep links that reveal identity out of the submission, since nothing should make the committee's job harder or the anonymity pointless. If a reviewer needs code to check a claim, put the essential computation in the paper.

## Preparing code anyway

This is advice. The page gives no format.

- A README that states the purpose, the dependencies and the command to reproduce each computation.
- Exact versions of the software and any solver.
- A fixed random seed, or exact arithmetic where the claim needs it.
- A licence.
- A tagged release you can cite in the full version.

## After acceptance

Add the link to the code to the full version that you post before the conference. The page says nothing about links in the LIPIcs version, so check the proceedings instructions.

## Output

```text
[Artifact step on the page] none described / <as shown> [Computation described in the paper] yes/no/n.a.
[No identifying link in the anonymous PDF] yes/no [Code posted with the full version] yes/no/n.a.
```

## Reverify each cycle

- Whether the page adds an artifact or software step.
