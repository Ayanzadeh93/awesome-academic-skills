---
name: ecai-experiments
description: Use when planning experiments or analysis for an ECAI paper whose evidence must fit 7 pages: choosing baselines, budgets, repeated runs, tests, and showing failure cases for a broad AI audience. Does not run anything.
---

# ECAI experiments

## What reviewers are told to weigh

The call lists relevance, clarity, significance, originality, technical soundness, reproducibility, scholarship, potential impact and quality of presentation. For experiments that means soundness and reproducibility first, and impact only if the evidence is trusted.

## Start from the claim

| Claim | What would test it | What would hurt it |
|---|---|---|
| Better than the state of the art | Strong baselines at equal budget | A baseline tuned harder than yours |
| General across settings | At least two different domains or datasets | One domain only |
| Efficient | Measured time and memory | Gains vanish at scale |
| Safe or robust | A failure study, not only average cases | Worst case never shown |
| Responsible (for that track) | Evaluation of the property claimed, with the people or data affected named | A claim of fairness measured on one attribute |

## Compact evidence for 7 pages

One main table, one analysis figure and one failure study usually carry a paper. Put long tables in supplementary material (up to 50 MB, anonymised), and remember reviewers need not read it.

## Budgets, seeds and tests

- State the search space and the number of tuning runs for every method.
- Report variance over seeds or splits, and use an interval or a paired test when differences are small.
- Say what hardware and how long.
- Keep the test data untouched until the end.

## Different AI areas, different evidence

| Area | Typical evidence |
|---|---|
| Learning | Benchmarks, ablations, calibration, shift |
| Planning and search | Coverage, plan cost, runtime on standard domains |
| Knowledge representation | Complexity results, expressiveness, case studies |
| Multiagent | Equilibrium or welfare results, simulation with stated models |
| Language models and agents | Held-out tasks, contamination check, human evaluation protocol |

## Ethical implications

If the evaluation uses people's data, state the source, consent and what you do about misuse. A short ethics statement may go in the body or the reference pages.

## Output

```text
[Claims] <n> [Each tested] yes/no
[Baselines equal budget] yes/no [Seeds or splits] <n>
[Failure study] present/missing [Ethics statement] yes/no/not needed
```

## Reverify each cycle

- Review criteria and the supplementary size.
