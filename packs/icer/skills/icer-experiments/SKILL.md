---
name: icer-experiments
description: Use when planning or auditing the methods and evidence in an ICER paper: soundness relative to claims, qualitative and quantitative standards, power, replication and the guidance reviewers receive on what not to criticise. Does not run anything or give ethics approval.
---

# ICER experiments

## The criterion

Criterion B says the submission's methods or innovations soundly address its research questions. The guidelines call this the single most important difference between research papers and other knowledge sharing in computing education, such as experience reports, and the source of the certainty researchers can offer. Soundness is relative to claims, so the first task is to decide what you claim.

## Start from the claim

| Claim | What would support it | What would hurt it |
|---|---|---|
| Causal effect | A design that supports causal inference | A correlational design with causal wording |
| A relationship | Described correlation, with the sample and measure | Over-generalising from a convenience sample |
| How learners experience something | Rigorous qualitative analysis, with process described | Quotes picked to fit |
| A tool improves learning | A comparison and a learning measure | Satisfaction used as the outcome |
| A replication | Close match to the original, with differences listed | Changing too much to compare |

## Describe the research process fully

The paper must describe the process well enough for a reader to judge soundness. Cover participants and recruitment, context (course, level, institution described without identifying it), instruments and their validation, procedure, coding scheme and how disagreements were resolved, and the analysis plan. State limitations and threats to validity.

## What the guidelines tell reviewers not to do

These shape what a defensible paper looks like.

- Do not apply quantitative criteria to qualitative methods. Criticising a case study for a small N misses the point.
- Do not downgrade the absence of a significant difference if the study had power to detect one. A lack of difference can be a discovery.
- Do not ask for more than the paper claims, for example demanding knowledge transfer from a study that never claimed it.
- Do not rely on inexpert anecdotal judgment about a tool.

So report power, or the logic of the sampling, and say plainly what you did not claim.

## Statistics

Report effect sizes with intervals and the test and its assumptions. Say how clustering by class or instructor was handled. For multiple comparisons, say how you handled them.

## Qualitative work

Describe the epistemology, the data, how themes were built, and the steps for trustworthiness. The guidelines cite Tracy and Checkland and Howell on recoverability, so a reader should be able to see how you reached your interpretation.

## AI-assisted learning studies

If learners used generative AI, state which model, version, date, settings and prompts or instructions, and how you handled the fact that outputs vary. Describe what students were told and what they were allowed to do.

## Human participants

HotCRP requires you to declare ethics approval and to confirm you have read the ACM policy on research involving human participants. Be prepared to show compliance. Where no local regulation exists, authors must at a bare minimum be prepared to show compliance with the policy's principles.

## Output

```text
[Claim type] causal / relational / experiential / tool / replication
[Methods match claims] yes/no [Process described for recoverability] yes/no
[Power or sampling logic stated] yes/no [Limitations section] yes/no
[Ethics approval declared] yes/no
```

## Reverify each cycle

- The review criteria and the human participants policy.
