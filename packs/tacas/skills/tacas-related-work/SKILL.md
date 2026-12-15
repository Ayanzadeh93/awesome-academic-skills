---
name: tacas-related-work
description: Use when writing or auditing the related-work and comparison material of a TACAS paper, especially the tool-paper requirement to compare with other tools and with previous versions of the same tool. Builds a comparison table with versions and configurations. Does not claim completeness of any survey.
---

# TACAS related work

## What the call requires

The 2027 TACAS page says regular tool papers must clearly describe the problem, its importance, related work, the techniques used and their novelty, and must present benchmarking "including comparisons with other tools and previous versions of the tool". Research papers must "identify and justify a principled advance", which requires saying what the advance is relative to. Case-study papers must describe "various related techniques" for the case-study problem. Read on 2026-12-14 from https://etaps.org/2027/conferences/tacas/.

## Two kinds of comparison

| Kind | Where it lives | Evidence |
|---|---|---|
| Conceptual | Related-work section | Which problem class, guarantees, input language or algorithm family each approach covers |
| Empirical | Evaluation section | Same benchmarks, same resource limits, versions and configurations stated |

A claim of novelty in the related-work section should be backed by a row in the empirical comparison whenever a runnable competitor exists.

## Comparison table

For each nearest approach, record:

| Field | Content |
|---|---|
| Name and version | Release or commit used |
| Problem solved | Same as yours, a subset, or a superset |
| Guarantee | Sound, complete, bounded, heuristic |
| Input | Language, format, restrictions |
| Last release | Whether it is still maintained |
| Why it is or is not in the experiments | One honest line |

Include tools that beat you on some benchmark. Hiding a stronger tool is the most common reason reviewers distrust a tool paper.

## Previous versions

For a new version of an existing tool, the call asks for comparisons with previous versions. Run the old version on the same benchmarks and report both the gains and any regressions. If a feature was removed, say so.

## Where a competition shaped the field

The ETAPS call says SV-COMP and Test-COMP are hosted at ETAPS. If your area has a community competition, say whether you used its benchmark sets and rules, and cite the report you used for the other tools' numbers. This is advice, not a requirement in the call.

## Third person for research papers

Cite your own earlier work as you would anyone else's, because research papers are double-blind. Do not write "in our previous tool".

## Audit

- Search for the three closest papers of the last two years and the most-cited paper in the area. Confirm each is placed.
- Check that every tool you compare is cited with its version.
- Check that no claim of "first" survives a search of the proceedings of TACAS, CAV and related venues for the last three years.

## Output

```text
[Nearest approaches] <n> [Versions and configs recorded] yes/no
[Stronger competitor shown] yes/no/none exists
[Previous version compared] yes/no/n.a. [Own work in third person] yes/no/n.a.
```

## Reverify each cycle

- The tool-paper requirements on the live TACAS page.
