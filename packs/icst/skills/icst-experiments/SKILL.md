---
name: icst-experiments
description: Use when planning or auditing the evaluation of an ICST paper: subjects, baselines, budgets, repeated runs for randomised techniques, statistical tests, fault and bug evidence, and threats to validity. Does not run anything.
---

# ICST experiments

## What the call asks of evidence

The research call wants novel, original work that advances the state of the art, and welcomes case studies, replication studies and empirical papers. It asks for all information needed to replicate the results, and for an anonymised replication package. So the evaluation must be complete and repeatable.

## Start from the claim

| Claim | What would test it | What would hurt it |
|---|---|---|
| Finds more faults | Real faults on real subjects, equal time budget | Only seeded faults or toy programs |
| Higher coverage or mutation score | Same budget and seeds protocol across tools | One run per subject |
| Faster | Wall-clock time on stated hardware | A different timeout per tool |
| Generalises | Several languages, domains or projects | One project |
| Helps developers | A study with developers on real tasks | Developers replaced by students without saying |

## Subjects and baselines

- Choose subjects from published benchmarks where they exist, and say why you left out any that fit.
- Run the strongest available tools as baselines, with their recommended configurations.
- Give every tool the same time and resource budget.
- For learning-based and LLM-based techniques, state the model name, version, date, prompts and settings.

## Randomised techniques need repetition

Fuzzers, search-based tools and sampled LLM outputs vary from run to run. Repeat each run many times, report the distribution, and use a non-parametric test and an effect size. Say how many repetitions and why that is enough.

## Evidence of faults

Count a fault only when you can show it is real: a confirmed bug report, a fix, or an independently reproduced failure. Say how you deduplicated failures, and how you handled flaky results.

## Empirical studies

Give the research questions, the data source, the selection criteria, the coding or measurement procedure and the analysis. For mining studies, say how you handled bots, forks and duplicates.

## Threats to validity

List threats you could not remove, and what you did about them. The call does not name criteria, but a replication reviewer will look for this.

## Negative results

Report where the technique fails or adds nothing. Reviewers trust a paper that shows its limits.

## Output

```text
[Claims] <n> [Each tested] yes/no [Baselines at equal budget] yes/no
[Repetitions and test] <n>, <test, effect size> [Real faults confirmed] yes/no
[Threats section] yes/no [Failure cases shown] yes/no
```

## Reverify each cycle

- Whether the call names review criteria or adds a reproducibility requirement.
