---
name: icdcs-related-work
description: Use when positioning an ICDCS paper: original and unpublished work that is not under concurrent submission, double-blind treatment of your own prior work, and preprints allowed but discouraged with a different title and abstract. Does not choose citations.
---

# ICDCS related work

## What the call states

Read on 2026-12-15 from the ICDCS 2026 call for papers (https://icdcs2026.icdcs.org/calls/call-for-papers/) and the conference site (https://icdcs2026.icdcs.org/). These are the 2026 rules for the 46th ICDCS (Seoul, 22 to 25 June 2026); the ICDCS 2027 call could not be read from this environment. The next edition's call wins.

- "Papers must be original and unpublished and must not be submitted concurrently for publication elsewhere."
- Review is double-blind, so your own earlier work has to be cited without revealing it is yours: no "in our previous work [1], ….".
- Preprints: "While authors can upload their paper to institutional or other preprint repositories such as arXiv.org before reviewing is complete, we generally discourage this since it places anonymity at risk. If authors decide to upload their paper to a preprint site, they must make sure that the title and abstract of their submission to ICDCS are different from the title and abstract of the preprint version, so that it is not immediately obvious that the two versions are by the same authors and with the same content."
- "A set of highly selected IEEE ICDCS 2026 papers will be considered for publication in the IEEE Transactions on Parallel and Distributed Systems (TPDS)", after an extension process and a review by a TPDS editor.
- The call states no rule on extended versions of workshop papers; ask the program chairs.

## Method (advice)

1. Group prior systems by problem (consensus, scheduling, storage, serving, edge offload) and by the assumptions each makes.
2. For each close system or protocol, state what it assumes and what yours relaxes.
3. Cite your own prior work in the third person and keep its name out of the text.
4. If you post a preprint, change the title and abstract first.

## Output

```text
[Closest prior systems and difference] <list> [Parallel submissions elsewhere] none/<list> [Own work cited in third person] yes/no [Preprint title and abstract differ] yes/no/n.a.
```

## Reverify each cycle

- The originality sentence and the preprint paragraph.
