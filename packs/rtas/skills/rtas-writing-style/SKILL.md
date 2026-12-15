---
name: rtas-writing-style
description: Use when drafting or cutting an RTAS paper to 11 pages of technical content in IEEEtran 10pt: state the timing properties up front, motivating real systems, lessons learned or a case study, and an AI disclosure in the Acknowledgments. Based on the 2027 pages. Does not write the paper.
---

# RTAS writing style

## What the pages require

Submissions use the IEEE conference template with 10pt font, default margins and default line spacing. For LaTeX the page gives `\documentclass[10pt, conference]{IEEEtran}`. "The main body of the submission is strictly limited to 11 pages of technical content. Additional pages are permitted only for acknowledgments and references." The call asks authors to "specifically state the types of timing-related properties addressed" and "how their work can be used or built upon". The program chairs may desk-reject for violating the format or page limits. Read on 2026-12-15 from https://2027.rtas.org/cfp/ and https://2027.rtas.org/submission/.

## Structure

| Part | Content |
|---|---|
| Introduction | The system, the timing requirement, why existing approaches miss it, the contribution list |
| Timing properties | The exact property addressed: deadline, WCET bound, latency percentile, jitter, isolation, throughput under a bound |
| Model or system | Task or request model, platform, assumptions, in a form a practitioner can map to a real system |
| Approach | The method or the design, and the argument for the timing guarantee |
| Evaluation | Real implementation, case study or, for Track 2, a case study from a real system |
| Lessons or discussion | What the experiments teach and where the approach fails |
| Related work | Position against the closest timing-aware work |

## Track-specific writing

- Track 1: say what runs on which platform, and give "the key lessons learned" from the experiments or the case study.
- Track 2: describe "the main context or use case" and give "clear motivating examples based on real systems". Show that the system model and assumptions "reflect actual needs".

## Precision rules

- Name the kind of guarantee: hard, probabilistic, statistical bound or measured percentile.
- Say how the bound was obtained and what it assumes.
- Separate analysis results from measurements.
- Report worst case, tail or distribution and not only a mean.

## Anonymity and disclosure

Submissions follow the TCRTS Double-Anonymous Submission Requirements, which the call links to and which this skill has not read. Read them before drafting. If generative AI was used, disclose it in the Acknowledgments with the exact sections or artifacts assisted. Every author needs an ORCID iD.

## Output

```text
[Timing property stated] yes/no [Body pages] <n>/11 [Real-system motivation or lessons] yes/no
[Guarantee type named] yes/no [AI disclosure in Acknowledgments] yes/no/n.a.
```

## Reverify each cycle

- The page limit, the template line and the scope statement on the next call.
