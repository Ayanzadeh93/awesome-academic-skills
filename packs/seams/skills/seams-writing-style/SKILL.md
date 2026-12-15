---
name: seams-writing-style
description: Use when writing or tightening a SEAMS paper in the IEEE conference format: full, short or industry length, an explicit adaptation loop, lightweight double-anonymous prose, and the GenAI and reference rules. Does not check the template.
---

# SEAMS writing style

## The budget

| Type | Pages |
|---|---|
| Full | 10, plus 2 for references |
| Short | 6, plus 1 for references |
| Industry | 4, plus 1 for references |

The format is IEEE, `\documentclass[10pt,conference]{IEEEtran}`, with no compsoc option. Last year's call used the ACM format, so do not reuse an old template. Read on 2026-12-10 from the 2027 call.

## A plan for a 10-page full paper

| Part | Pages |
|---|---|
| Introduction, problem, contributions | 1.25 |
| Background and related work | 1 |
| Approach | 2.5 |
| Evaluation design | 1.25 |
| Results and discussion | 2.5 |
| Threats to validity, conclusion | 1.5 |

For a short paper, spend the space on the problem, the idea and a concrete research plan. For an industry paper, spend it on the context, what was done and what you learned.

## Make the adaptation loop explicit

Draw the loop: what is monitored, how a situation is detected, how a plan is chosen, what is executed and what stays fixed. Name the uncertainty the system faces and say whether it is known at design time or only at run time. A reader should be able to tell exactly what adapts.

## State the guarantee

If you claim a guarantee, such as a bound on a quality attribute or a convergence property, say under which assumptions. If you claim an improvement, say against what baseline and under which scenario.

## Lightweight double-anonymous prose

The review is lightweight double-anonymous. Omit author names, cite your own work in the third person and keep any additional online material anonymised. Do not name the lab in a tool or a dataset name.

## The GenAI rule

The call says authors follow the IEEE and ACM policies and must disclose generative AI use, except for grammar-style editing. A hallucinated or fabricated reference leads to desk rejection without review, so check every reference yourself.

## Concrete example first

Open with a small adaptive scenario, such as a service that must reconfigure under load, then show how the approach handles it. Abstract descriptions of loops are hard to judge.

## Output

```text
[Type] full / short / industry [Body pages] <n>/<limit> [References] <n>/<limit>
[Loop drawn and labelled] yes/no [Assumptions of any guarantee stated] yes/no
[Third-person self-citation] yes/no [GenAI disclosed] yes/no/not used
```

## Reverify each cycle

- The template, page limits per type and the GenAI wording.
