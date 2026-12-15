---
name: cgo-related-work
description: Use when writing or auditing the related work of a CGO paper, comparing with existing compilers, tools and published techniques, treating tool papers' novelty-or-better-solution test and citing your own work without revealing identity. Does not claim a complete survey.
---

# CGO related work

## What the call implies

For tool papers the call says there need not be novel research in how the tool works, but it must solve a novel problem or solve a problem "in a novel (and better) way compared to existing tools". Practical experience papers must make clear where the novelty comes from. Standard papers are original contributions. Double-blind review means prior work is cited in the third person, and references are not omitted. Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

## Map the neighbourhood

| Area | What to cite |
|---|---|
| Compiler infrastructure | The framework or IR you build on or compare with |
| Optimization and analysis | The nearest published pass, analysis or transformation |
| Code generation for the target | Prior generators for the same hardware |
| Runtime and JIT | Dynamic compilation and runtime systems that do the same job |
| Autotuning and ML-based optimization | Learned heuristics and search for the same problem |
| Hardware support | Architectural features that cover the same need |

## Comparison table

| Field | Content |
|---|---|
| System and version | The compiler or tool, release or commit |
| Problem solved | Same, a subset or a superset |
| Approach | One line |
| Performance claim | What the original paper measured and on what |
| Why compared or not | One honest line |

Include the strongest production compiler as a baseline, with the flags used. A speedup over `-O0` does not support a claim.

## Tool papers

Say what existing tools do for the same problem and what is missing. Explain why the problem is novel or why your solution is better. A table of features helps.

## Practical experience papers

Cite earlier experience reports and the original technique papers. Say what is new: a new system, a unique implementation, or a conclusion that earlier papers did not draw.

## Self-citation

The call's rule is to reference and discuss past work in the third person, as if extending someone else's research. Do not drop the references to hide identity.

## Check novelty

Search the last three years of CGO, PLDI, ASPLOS, CC, PPoPP and MICRO for the same idea, and look at open-source compiler repositories for an upstream implementation.

## Output

```text
[Nearest compilers and techniques compared] <n> [Strongest baseline included] yes/no
[Novelty or better-solution statement for tool papers] yes/no/n.a.
[Own work in third person with references kept] yes/no
```

## Reverify each cycle

- The tool and practical selection criteria.
