---
name: aied-experiments
description: Use when planning or auditing the evidence in an AIED paper: learning outcomes, study design, samples, offline evaluation of models, simulated students, and how reviewers read pedagogical grounding. Does not run anything or advise on ethics approval.
---

# AIED experiments

## What the call signals about evidence

The 2027 theme criticises AI tools built without pedagogical consideration and applications that put technological capability ahead of "theoretical grounding and rigorous empirical validation". It asks for contributions with robust evidence. The Human aspects area names empirical evaluations of student learning, whether quantitative, qualitative or mixed methods. The Technical area names new methods for evaluating AIED systems.

## Start from the claim

| Claim | What would test it | What would hurt it |
|---|---|---|
| Learners learn more | Pre and post measures, a comparison condition, a stated effect size | Engagement used as a proxy for learning |
| A model predicts learner state | Held-out learners, not only held-out rows | Leakage across a student's rows |
| A system helps teachers | Teachers using it in realistic conditions | Researchers playing the teacher |
| A method is fair | Subgroup results with sample sizes | A single average over everyone |
| A simulated student is realistic | Comparison with real learner data | Agreement with the designer's own expectations |

## Study design

- State who participated, how many, how they were recruited, and the setting.
- Give the comparison condition and how learners were assigned.
- Name every outcome measure and its reliability, and say which were planned in advance.
- Report attrition and how you treated missing data.
- A pre-registered plan can be linked anonymously, which the call permits.

## Offline versus learning gains

A model that predicts well offline does not show that learners benefit. Say which claim you are making. For language-model tutors, check the correctness of what they say, not just user satisfaction, and describe how outputs were sampled and rated.

## Samples and subgroups

The call asks authors to describe sample characteristics, procedures for inclusive and representative sampling, and barriers to them. Report demographic breakdowns when they are available and appropriate, and say what the sample cannot speak for.

## Statistics and effect sizes

Report effect sizes with intervals, and the test and its assumptions. With small classes, say how clustering by classroom was handled. A significant p-value on a tiny effect is not a learning gain.

## Failure and null results

Show where the system does not help, for example for low-prior-knowledge learners, and report null results plainly. Reviewers read the theme as asking for evidence, not demonstrations.

## Output

```text
[Claims] <n> [Each tested] yes/no [Comparison condition] <name>
[Sample described incl. barriers] yes/no [Effect size and interval] yes/no
[Subgroup results] present/missing [Null results shown] yes/no
```

## Reverify each cycle

- The theme wording and the areas of interest, since they set the expected evidence.
