---
name: ecir-experiments
description: Use when planning or auditing experiments for an ECIR paper: test collections, baselines, tuning budgets, metrics and significance tests, user studies and the evaluation criteria the replicability and resource calls publish. Does not run anything.
---

# ECIR experiments

## What the calls say reviewers check

The replicability call is the most specific. Its reliability questions apply well to any experimental paper: is the evaluation methodology in line with the research challenge, are baselines representative of the available algorithm types, are parameters and hyperparameters described, are algorithms and baselines adequately tuned. Its impact and novelty questions ask whether conclusions are obvious and whether the work adds new baselines, experiments or evaluation criteria.

The full-paper call asks for work that makes, or has the potential to make, a significant contribution.

## Start from the claim

| Claim | What would test it | What would hurt it |
|---|---|---|
| Better ranking | Several collections, strong tuned baselines, equal budgets | One collection, baselines at defaults |
| More efficient | Latency and memory at stated hardware and index size | Quality drops that the paper hides |
| Better recommendation | Standard splits, several datasets, stated negative sampling | Leakage in splitting or an easy sampled metric |
| Better evaluation | Agreement with established judgments and stability across systems | Only synthetic data |
| Helps users | A user study with stated tasks and participants | A simulated user taken as real |

## Tuning and fairness of comparison

- Give each method the same tuning budget and the same validation data.
- State grids and the number of trials.
- Keep test judgments out of tuning.
- Report the version and settings of every baseline, including any reranker and its first-stage retriever.

## Significance and variance

Report a paired test across queries or users, and say which one and how you handled multiple comparisons. Report variation across seeds for neural methods. A small average gain with no test is weak evidence.

## Collections and judgments

Say how relevance was judged, the pooling depth and how many results are unjudged. Check contamination when a language model could have seen the collection. For generative or retrieval-augmented systems, separate retrieval quality from answer quality.

## Replicability papers

Frame the work as replicate (same setup, different team) or reproduce (different setup, different team). Report what matched, what did not, and what you learned from the communication with the original authors. A successful replication is not required, but a rigorous process is.

## Resource papers

Evaluate the resource: quality of annotations, agreement, coverage, bias, and a baseline experiment showing what it enables. If it contains data from people, document the ethics procedure.

## Output

```text
[Claims] <n> [Each tested] yes/no
[Baselines tuned equally] yes/no [Significance test] <name>
[Collections] <n> [Failure analysis] present/missing
```

## Reverify each cycle

- Review criteria per track, especially replicability and resource.
