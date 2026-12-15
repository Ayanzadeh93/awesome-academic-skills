---
name: ppsn-related-work
description: Use when writing or auditing the related work of a PPSN paper across evolutionary computation, heuristics, theory, benchmarking and machine learning, with fair attribution of algorithm variants. Does not claim a complete survey.
---

# PPSN related work

## What the site implies

PPSN accepts all types of iterative optimization heuristics and their connections to machine learning and other AI approaches, from mathematical results to empirical studies. A related-work section therefore draws on several communities, and must credit the right ancestors of an algorithm or a result. The 2026 pages give no further requirement. Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/.

## Map the neighbourhood

| Area | What to cite |
|---|---|
| The algorithm family | The original algorithm and the variant you extend |
| Theory | Runtime analysis, convergence and landscape results close to yours |
| Benchmarking | The benchmark suite, its protocol and earlier results on it |
| Landscape analysis | Features and measures used to characterise problems |
| Algorithm selection and configuration | Tuning and hyper-heuristics relevant to your method |
| Surrogate-assisted and Bayesian optimization | The nearest model-based competitor |
| Machine learning | Learning-based operators, LLM-driven design, learned heuristics |
| Application domain | The best previous method for the application |

## Comparison table

| Field | Content |
|---|---|
| Method and source | The paper, and the implementation used |
| Problem class | Same, subset or superset |
| Budget and setup | How it was evaluated |
| Result | What it achieved on the same problems |
| Why compared or not | One honest line |

## Attribution of variants

Many heuristics have names that cover several variants. State exactly which variant you use or compare with, and cite the paper that defines it. If you re-implemented a method, say so and say how you checked it against the original.

## Theory papers

Say how the result relates to known bounds, whether it improves, matches or complements them, and under what assumptions.

## Check novelty

Search PPSN, GECCO, CEC, EvoStar and the main journals for the idea under another name. Search benchmark suites for earlier results on the same instances.

## Output

```text
[Areas covered] <list> [Variants and sources stated exactly] yes/no
[Nearest competitor with the same budget compared] yes/no
[Related theoretical results placed] yes/no/n.a.
```

## Reverify each cycle

- Any new related-work requirement on the next edition's page.
