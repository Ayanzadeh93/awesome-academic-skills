---
name: esem-experiments
description: Use when designing or auditing the empirical method of an ESEM paper: choosing the method for the question, sampling, instruments, analysis plan, qualitative rigour, effect sizes and validity threats. Does not run the study.
---

# ESEM experiments

## What the call asks of evidence

The technical track puts "strong emphasis" on methodological aspects and on assessing validity, and the review guidance defines soundness as the extent to which the key claims are supported by rigorous application of appropriate research methods. Read on 2026-12-10 from the 2026 call and the reviewing page. This skill covers the study design, not the writing.

## Match method to question

| Question | Method that can answer it | What would hurt it |
|---|---|---|
| Does X cause Y? | Controlled experiment or quasi-experiment | Convenience sample with no control |
| How do practitioners do or think about X? | Interviews, survey, field study | Respondents from one company |
| How common is X in the wild? | Mining study, with a stated sampling frame | Selection of projects not explained |
| What happened in one setting? | Case study, action research | Generalising from one case |
| What does the literature say? | Systematic review with strong synthesis | A list of papers with no synthesis |
| Does an earlier result hold here? | Replication | Changing too much to compare |

## Sampling and selection

State the population, the sampling frame, the inclusion and exclusion rules, and the final sample. For repositories, say how you handled forks, bots and duplicates. For people, say how you recruited and who dropped out.

## Instruments and procedure

Give the survey, interview guide, task or measurement definition. For measures, say why they measure the construct you name. For tasks, say how long, in what order, and with what training.

## Analysis plan

State the tests, the models and the corrections before the results. Report effect sizes and intervals. For models, report checks: assumptions, diagnostics, sensitivity. For machine-learning-based mining, report the validation scheme, the baselines and the leakage precautions.

## Qualitative rigour

Describe the coding scheme, the number of coders, how agreement was measured and how disagreements were resolved. Say when you stopped collecting data and why. Keep the codebook and the protocol for the artifact.

## Using language models as a method

If a model labels data, extracts features or plays a participant, validate it against human judgement on a sample and report agreement. Record model, version, date, prompts and settings.

## Threats to validity

List what you could not remove, by validity type, and what you did about each. Avoid a generic list.

## Output

```text
[Method fits question] yes/no [Sample and selection stated] yes/no
[Analysis plan before results] yes/no [Effect sizes and intervals] yes/no
[Coding agreement or model validation] <value> [Threats by type] yes/no
```

## Reverify each cycle

- The criteria on the reviewing page and the call's list of methods.
