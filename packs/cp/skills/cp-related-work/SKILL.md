---
name: cp-related-work
description: Use when writing or auditing the related-work section of a CP paper, mapping propagation, search, modelling, OR, SAT and ML neighbours, citing your own work without revealing identity, and comparing with solvers fairly. Does not claim a complete survey.
---

# CP related work

## What the call implies

CP welcomes papers that advance the underlying constraint technologies and papers that place CP within other disciplines such as operations research, machine learning, computational sustainability, quantum computing, computational biology and security. A paper at the boundary must therefore cite both sides. The review is double-blind, so self-citation must not reveal authorship. Read on 2026-12-14 from https://satlive.org/2026/01/20/cp26-cfp.html.

## Map the neighbourhood

| Area | What to cite |
|---|---|
| Propagation and filtering | The closest propagator or consistency level |
| Search and heuristics | Complete and heuristic search work on the same problem class |
| Modelling | Languages, global constraints and model transformations |
| SAT, MaxSAT, SMT, lazy clause generation | Boolean-level or hybrid solvers that compete on the same instances |
| OR and mathematical optimisation | MIP, column generation and decomposition approaches |
| Machine learning | Learning for or from constraint solving |
| Decision diagrams, dynamic programming | Alternatives for the same structure |

## Comparison table

| Field | Content |
|---|---|
| Approach and version | The solver, propagator or model |
| Problem class | Same, a subset or a superset |
| Guarantee | Complete, incomplete, optimal |
| Evidence | Where it was evaluated |
| Why compared or not | One honest line |

For application papers, include the previous best method for the same problem, whether it uses CP or not. The application track is about the effectiveness of CP, which is only credible against alternatives.

## Self-citation

For the double-blind review, cite your own earlier work as you would anyone else's. If a technical report existed before 8 March in the 2026 cycle, the call allows it but says not to reference it in the submission.

## Check the claim of novelty

Search the last three years of CP, the SAT and IJCAI-type venues, and OR journals for the same idea under another name. Look at the primary keywords you chose and search each.

## Output

```text
[Areas covered] <list> [Nearest approach per area compared] yes/no
[Alternatives outside CP considered for application papers] yes/no/n.a.
[Self-citations in third person] yes/no [Technical report not referenced] yes/no/n.a.
```

## Reverify each cycle

- The call's statement about the scope of CP and about technical reports.
