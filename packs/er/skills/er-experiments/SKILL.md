---
name: er-experiments
description: Use when planning or reporting the evaluation in an ER paper: case studies, empirical and qualitative studies, comparative and benchmarking studies, tool runs and formal properties, matched to full or short paper expectations. Does not run studies.
---

# ER experiments

## What the 2026 call states

The call lists how conceptual modeling work can be "showcased": "computational tools that advance the state-of-the-art", "ethnographic, qualitative, empirical case studies, and experience reports of applications", and "comparative and benchmarking studies". A full paper presents "fully developed research". A short paper gives "initial evidence", and may lack "final methodological steps", but it is also assessed on "the feasibility" of the contribution. Read on 2026-12-15 from https://er2026.org/cfp.html. The call sets no rule on statistics, sample size or tooling, so the choices below are advice.

## Choose the evaluation to match the claim

| Claim | Evidence that fits |
|---|---|
| A new modeling language or construct is expressive | Formal semantics and worked examples over real cases |
| It is easier to understand or use | An empirical study with users, with task, measures and analysis stated |
| It supports a task (integration, transformation, verification) | A tool run on realistic models, with size and time |
| It beats an alternative | A comparative study on the same inputs |
| It works in practice | A case study or experience report with context and lessons |

## Reporting checklist

| Item | Report |
|---|---|
| Subjects and models | Source, size, why representative |
| Procedure | Tasks, instruments, time, how data was analyzed |
| Measures | Definition of correctness, quality or comprehension used |
| Baseline | The alternative approach, configured fairly |
| Threats to validity | Internal, external, construct. Use the same headings every time |
| Ethics | Consent and approvals for human participants, where applicable |

## Pitfalls

- A running example presented as an evaluation.
- Student participants described without saying so.
- An empirical study whose analysis is chosen after seeing the data.
- A short paper promising results that the 10 pages do not show.

## Output

```text
[Evidence matches the claim] yes/no [Baseline configured fairly] yes/no [Threats to validity stated] yes/no
[Participants and ethics stated] yes/no/n.a. [Paper type matches maturity] yes/no
```

## Reverify each cycle

- The paper-type paragraph and the list of ways work can be showcased.
