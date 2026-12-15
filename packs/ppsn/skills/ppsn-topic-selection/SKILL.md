---
name: ppsn-topic-selection
description: Use when deciding whether a result fits PPSN and how to frame it, from rigorous mathematical results to empirical studies on iterative optimization heuristics and their links to machine learning. Based on the 2026 pages. Does not judge whether the idea is good.
---

# PPSN topic selection

## What PPSN is for

The 2026 site describes PPSN as a biannual open forum for the study of natural models, iterative optimization heuristics, machine learning and other artificial intelligence approaches. It started in natural computing, now "welcomes works on all types of iterative optimization heuristics", and also welcomes submissions on connections between search heuristics and machine learning or other AI approaches. Submissions "covering the entire spectrum of work, ranging from rigorously derived mathematical results to carefully crafted empirical studies" are invited. PPSN 2026 was the 19th edition, held 29 August to 2 September 2026 in Trento. These are the 2026 pages, read on 2026-12-14 from https://ppsn2026.disi.unitn.it/. The live site for the next edition wins.

## Fit check

Tick the characterisation that fits.

| Question | Fits PPSN if |
|---|---|
| Is the object an iterative optimization heuristic? | Evolutionary algorithms, swarm methods, local search, Bayesian optimization and similar |
| Is it about learning and search together? | Search heuristics for ML, ML for heuristics, surrogate models, algorithm configuration |
| Is it theory? | Runtime analysis, convergence, landscape theory, benchmarking theory |
| Is it empirical? | Careful studies with designed experiments, benchmarks, statistics |
| Is it a natural model? | Biological or physical models of computation |

The 2026 workshops and tutorials give a feel for the community: Bayesian and surrogate-assisted optimisation, explainable AI, high-performance nature-inspired computation, quantum versus classical optimisation, domain knowledge, hyper-heuristics, CMA-ES, constraint handling, landscape analysis, genetic improvement, GPU genetic programming and LLM-driven algorithm design. They are not part of the call text and are only a guide.

## The single paper type

The pages read describe one type of paper: up to 14 pages excluding references, in Springer LNCS, original and not simultaneously submitted elsewhere. There is no short-paper or track structure on the pages read. Workshop papers are separate and do not appear in the proceedings.

## Decision rules

- Choose PPSN if the paper concerns search or optimization heuristics, natural models, or their link to ML.
- Write the paper so that both theorists and empiricists can use it, since the call welcomes both ends of the spectrum.
- If the paper's main object is a machine-learning model and optimization is incidental, a machine-learning venue may fit better.

## Output

```text
[Fit] <which row of the table> [Paper type] full paper, 14 pages excl. references
[Theory / empirical / both] <which> [Natural-model or ML link stated] yes/no
```

## Reverify each cycle

- The scope paragraph and the submission guidelines of the next edition.
