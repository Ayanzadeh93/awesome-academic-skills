---
name: issre-writing-style
description: Use when drafting an ISSRE paper: argue novelty with concrete evidence, explain validation and its limits (RES), centre lessons learned (PER), or cover foundations, design and experiments (TAR). The call sets no style rules. Does not write the text.
---

# ISSRE writing style

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ISSRE2026.

- RES papers "should describe a novel contribution to the reliability of software systems. Novelty should be argued via concrete evidence and appropriate positioning within the state of the art. RES papers are also expected to explain the validation process and its limitations clearly."
- PER papers "should provide an in-depth exposition of practical experiences ideally performed by a collaboration of researchers and industry practitioners. The key contribution ... should be lessons learned" or new knowledge from empirical studies; "negative results are welcome".
- TAR papers: tool papers need a new tool or a novel and substantial extension, with (i) theoretical foundations, (ii) design and implementation and (iii) experiments with realistic case studies. Dataset papers give motivation and scope, collection method, structure and statistics, and use cases. Benchmark papers give design principles, task definitions and metrics, baseline results and a reproducibility package.
- The call states no template, wording or anonymity rule.

## Structure advice (not in the call)

| Section | RES | PER | TAR |
|---|---|---|---|
| Opening | Problem, claim, evidence | Context, goal, lessons | What the tool or artefact is and for whom |
| Core | Method | Setting and what was done | Design and implementation |
| Evidence | Evaluation and threats | Findings and negative results | Case studies, statistics or baselines |
| Close | Limits | Recommendations | Availability and use cases |

## Output

```text
[Category matches the structure] yes/no [Novelty argued with evidence] yes/no/n.a. [Limits of validation stated] yes/no
```

## Reverify each cycle

- The category paragraphs.
