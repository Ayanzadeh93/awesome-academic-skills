---
name: itcs-experiments
description: Use when an ITCS paper includes computational experiments or simulations alongside its theory. The 2027 page sets no experimental requirement at all, so this is advice on keeping them honest and subordinate to the proofs. Does not run experiments.
---

# ITCS experiments

## What the page says

The 2027 page asks that the submission "include clear proofs of all central claims". It sets no experimental requirement, no benchmark list and no statistics rule. Read on 2026-12-15 from https://itcs-conf.org/. Everything below is advice for a paper that has a computational part.

## When experiments help a theory paper

| Use | Example |
|---|---|
| Sanity check | A simulation showing that a model behaves as the theorem predicts |
| Motivation | A measurement that shows the problem arises in practice |
| Exploration | A computed example that suggests a conjecture, labelled as a conjecture |
| Counterexample search | Exhaustive search that bounds the range of a claim |
| Constant estimation | A numeric value for a constant the proof leaves implicit |

Experiments never replace a proof of a central claim. A numerical observation is not a theorem.

## Rules

- Label observations as observations and theorems as theorems.
- State the setting exactly: model, parameters, sample size, seeds, software.
- Say whether a computed bound is rigorous, as in interval arithmetic or exact arithmetic, or only numerical.
- Include negative results, such as an instance on which a heuristic fails.
- Keep the experimental section short, so that it does not displace the merits section in the first 10 pages.

## Computer-assisted proofs

If a proof relies on a computation, such as an exhaustive search or a solver run, describe the computation, say what is verified and state how the reader can check it. Treat the code as part of the proof, and say how it was tested. Post the code with the full version.

## Where the material goes

The page states no supplement upload. Put essential evidence in the paper, and put long tables or code in the full version that you post to arXiv, ECCC or ePrint.

## Output

```text
[Observations labelled as such] yes/no [Setting stated exactly] yes/no
[Rigorous vs numerical stated] yes/no/n.a. [Central claims proved, not experimented] yes/no
```

## Reverify each cycle

- Whether the page adds any experimental or artifact expectation.
