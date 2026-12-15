---
name: ijcar-experiments
description: Use when presenting IJCAR evidence: the page solicits evaluations of working systems and states no evaluation rule, so this lists what to report for proofs, calculi and system benchmarks. Lists what to report. Does not run experiments.
---

# IJCAR experiments and evidence

## What the page states

Read on 2026-12-15 from the IJCAR 2026 page on the TABLEAUX site (https://tableaux-conf.github.io/web/ijcar-2026). That page states topics, the three constituent conferences, venue, program chairs, invited speakers and dates only. It states no template, page limit, anonymity rule, review criteria, rebuttal rule, artifact, talk or poster rule. The official FLoC page for IJCAR (https://www.floc26.org/ijcar) is a JavaScript shell that could not be read, so the full call text was not available and the live call wins.

- "descriptions/evaluations of working automated deduction systems or proof assistant systems are solicited".
- No benchmark, timeout or statistics rule is on the page.

## Report this (advice)

| Item | Detail |
|---|---|
| Result | Soundness, completeness, complexity, with the logic fixed |
| Proofs | Full proof or sketch with the location of the full one |
| Benchmarks | Library and version (for example TPTP or SMT-LIB), problem count |
| Resources | Timeout, memory, hardware, solver versions and options |
| Comparison | Strongest relevant systems, same limits |
| Failures | Problems unsolved or wrong, not only solved ones |

## Output

```text
[Results stated against a fixed logic] yes/no [Benchmarks and limits stated] yes/no/n.a. [Failures reported] yes/no
```

## Reverify each cycle

- The full call for system-paper requirements.
