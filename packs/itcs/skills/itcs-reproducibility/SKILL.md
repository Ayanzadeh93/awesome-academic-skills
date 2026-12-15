---
name: itcs-reproducibility
description: Use when making an ITCS paper verifiable: precise definitions, theorem statements with quantifiers, complete proofs of all central claims, the full version posted online before the conference, and any computation described. The page has no checklist. Does not check proofs.
---

# ITCS reproducibility

## What the 2027 page states

The submission "should include clear proofs of all central claims". Authors are encouraged "to post full versions of their submissions in a freely accessible online repository such as Arxiv, the ECCC, or the Cryptology ePrint archive. It is generally expected that authors of accepted papers will make full versions of their papers, with proofs, available before the conference begins." The page has no reproducibility checklist, no artifact process and no code-submission step. Read on 2026-12-15 from https://itcs-conf.org/. The items below are advice.

## What a verifier needs

| Item | Provide |
|---|---|
| Definitions | Every object, model and notion used, defined before use |
| Statements | Each theorem with its quantifiers, assumptions and parameters |
| Proofs | Each central claim proved, each lemma proved or cited with an exact statement |
| Dependencies | Which results rest on which, including cited ones |
| Complexity claims | The model of computation and what is counted |
| Probabilistic claims | The probability space, the event and the error bound |
| Computation | Code and a description, if a proof or an example depends on it |

## Consistency checks

- Every symbol in a theorem is defined.
- The model in the lemmas matches the model in the main theorem.
- Constants are tracked, or the asymptotic notation says what is hidden.
- Cited results are used in the setting in which they are stated.
- Example computations agree with the formulas.

## Where the full details go

The page recommends the merits in the first 10 pages and clear proofs of the central claims in the submission. It states no length limit. If the full proof is long, give the idea in the body and the complete proof in the same submission, and post the full version.

## Before the conference

Post the full version with proofs to arXiv, ECCC or ePrint. Add the link to the camera-ready where the format allows.

## Output

```text
[Definitions precise] yes/no [All central claims proved] yes/no [Dependencies listed] yes/no
[Full version posted or planned] yes/no [Computation described] yes/no/n.a.
```

## Reverify each cycle

- Whether the page adds a checklist or an artifact step.
