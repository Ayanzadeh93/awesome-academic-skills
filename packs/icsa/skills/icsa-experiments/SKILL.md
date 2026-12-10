---
name: icsa-experiments
description: Use when planning or auditing the evidence in an ICSA paper: case studies, surveys and interviews, mining studies, controlled experiments or tool evaluations of an architecture technique, plus threats to validity and verifiability. Does not run anything.
---

# ICSA experiments

## What the call asks of evidence

The 2027 call names rigor and soundness, and verifiability and transparency, among its review criteria. It also expects accepted papers to come with an artifact. Plan the evidence so a reviewer can follow it and, later, repeat it. Read on 2026-12-10.

## Choose the method for the claim

| Claim | Method that can support it | What would hurt it |
|---|---|---|
| A technique recovers or checks architecture better | Evaluation against ground truth on several systems | Only one system, or ground truth made by the authors alone |
| Practitioners decide in a certain way | Interviews or survey with a stated sample | Respondents who are all from one company |
| A pattern improves a quality attribute | Controlled comparison or measurement on real systems | Measurements that confound pattern with team |
| Systems evolve in a certain way | Mining study with a stated selection | Selection of projects not explained |
| A method helps designers | A study with designers on a realistic task | Students without saying so |

## Subjects

State how you chose them, how many there are, their age and size, and what you excluded. If you could only study open source systems, say that and say what it limits.

## Ground truth and baselines

For recovery or conformance techniques, say who produced the ground truth, how disagreements were resolved and how reliable it is. Compare with the strongest available tool at its recommended configuration.

## Qualitative studies

Give the protocol: sampling, interview guide, coding scheme, number of coders, agreement and how disagreements were resolved. Keep the interview guide or the coding book for the artifact.

## Quality attributes need a measurement

If the claim is about performance, maintainability, security or energy, say how you measure it, on what workload or code base, and with how many repetitions.

## Threats to validity

List threats you could not remove and what you did about them, in terms of your subjects, your measures and your analysis.

## Negative and null results

Report where the technique does not work or the hypothesis does not hold. The call's emphasis on rigor and soundness favours a candid account.

## Output

```text
[Method fits claim] yes/no [Subjects chosen and counted] yes/no
[Ground truth source and reliability] stated/not stated [Baselines] <list>
[Repetitions or coding agreement] <values> [Threats section] yes/no
```

## Reverify each cycle

- Whether the criteria list changes or adds a reproducibility requirement.
