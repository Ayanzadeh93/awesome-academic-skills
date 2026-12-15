---
name: sat-related-work
description: Use when writing or auditing the related-work section of a SAT paper, with solver and encoding comparisons, a tool paper's enhancement over earlier versions and fair citation of competitions and solvers. Does not claim a complete survey.
---

# SAT related work

## What the call implies

The 2026 call says tool papers describing tools that have already been presented are expected to contain significant and clear enhancements. Long and short papers are judged on original research with enough detail to assess its merits. Case-study and application papers must describe strengths and weaknesses of approaches. Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp.

## Map the neighbourhood

SAT spans several communities. Place the paper in each that it touches.

| Community | What to cite |
|---|---|
| Solving, CDCL and local search | The solver lineage you build on and the closest recent techniques |
| MaxSAT, PB, QBF, SMT, model counting | The nearest solver or algorithm in the same problem class |
| Proof complexity | Lower bounds and proof-system results related to your statement |
| Encodings | Earlier encodings of the same constraint or problem |
| Applications | The previous best method in the application domain |

## Comparison table

| Field | Content |
|---|---|
| Name and version | The release or commit |
| Problem class | Same as yours, subset or superset |
| Approach | One line on the technique |
| Guarantee | Complete, incomplete, certified |
| Why compared or not | One honest line |

Include a stronger tool where one exists. A solver paper that omits the state of the art is not credible.

## Tool papers

State what is new compared with every earlier paper on the same tool, and run the earlier version on the same benchmarks. The call's wording is "significant and clear enhancements".

## Competitions

If a community competition or standard benchmark set is relevant to your area, say whether you used its benchmarks and rules, and cite its report for other solvers' results. This is advice, not a requirement in the call.

## Citation hygiene

- Cite the paper for a technique, not only the solver that implements it.
- Do not cite an AI system as a source. The call says AI systems cannot be citable sources.
- Check every reference. The call makes authors responsible for the veracity of all text.

## Single-blind

Review is single-blind, so self-citation need not be anonymised. Still avoid "our earlier work" as an argument from authority.

## Output

```text
[Communities touched] <list> [Nearest solver or algorithm compared] <name, version>
[Stronger competitor included] yes/no/none exists
[Tool-paper enhancement over earlier versions stated] yes/no/n.a.
[References checked] yes/no
```

## Reverify each cycle

- The tool-paper rule and the AI-citation rule.
