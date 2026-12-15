---
name: ecml-pkdd-experiments
description: Use when planning experiments for an ECML PKDD paper: baselines, data splits, hyperparameter budgets, repeated runs, statistical tests, and the real-world evidence an Applied Data Science paper needs. Does not run anything.
---

# ECML PKDD experiments

## What the reviewers check

Research-track reviewers judge technical quality and contribution to the state of the art. ADS reviewers judge soundness of methodology and evaluation, practical impact and transparency. Both read the experiments for whether they support the claim, not for size.

## A plan the claim dictates

Write each claim and the experiment that could refute it.

| Claim | Experiment that tests it | Result that would hurt |
|---|---|---|
| Better accuracy than baseline B | Same splits, same tuning budget | Equal after B is tuned |
| Faster | Wall-clock on the same hardware, with variance | Gain disappears at scale |
| More robust | Shift, noise or missingness | Robustness only on one shift |
| Useful in practice (ADS) | Deployed or retrospective study with the real metric | Only offline proxy metrics |

## Baselines and budgets

- Tune baselines as hard as your method. State the search space and the number of trials for each.
- Include a simple strong baseline, not only the latest deep model.
- Report the data splits, how leakage was prevented, and whether time order was respected for temporal data.

## Repeated runs and tests

Run enough seeds to show variance. Report mean and spread, and use a paired test or an interval when differences are small. Do not select the best seed. If you tune on the test set by accident, say so and redo it.

## For the ADS track

The call asks for the real problem, data characteristics such as size, quality and heterogeneity, the methodology including data preparation and validation, results and domain impact, and a clear statement if the solution is deployed. Show a result in the domain's own unit (cost saved, time, errors avoided), not only an F1 score.

## Ethics belongs in the plan

The submission form asks about ethical implications, for example personal data, inference of personal information, or military and policing use. Decide what you will say while you design the data collection, not at the end.

## Page budget

References are inside the 16 pages. Put the headline table in the paper and move extra ablations to the appendix, which is submitted separately and may not be read.

## Output

```text
[Claims] <n> [Each has a refuting experiment] yes/no
[Baselines tuned with equal budget] yes/no [Seeds] <n>
[Test or interval used] <name> [ADS real-world metric] <metric> / not applicable
[Ethical implications drafted] yes/no
```

## Reverify each cycle

- Evaluation expectations for each track and the ethics wording.
