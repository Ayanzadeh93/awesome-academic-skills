---
name: itc-related-work
description: Use when writing related work for an ITC submission: the calls require author names and affiliations and state no blind-review rule, so no anonymization is stated. This skill lists what to compare and what the calls say about novelty and duplicate submission. Does not search the literature.
---

# ITC related work

## What the calls state

- Submissions must include the "name, affiliation, e-mail address of each author". The 2027 and 2026 calls, read on 2026-12-15 from the call PDFs on https://www.itctestweek.org/, mention no double-blind or anonymization rule. Do not anonymize unless the submission system tells you to.
- Novelty: "Submissions must clearly describe the work's status, contribution, novelty, and significance."
- Duplicates: "Papers under simultaneous review or already accepted by another conference will be summarily rejected."
- For a poster: "Poster acceptance does not prevent future submission as an ITC paper in 2028", so a poster does not count as the paper's prior publication in that sense.

## What to cover

| Item | Why |
|---|---|
| The closest prior test method for the same fault model | Novelty is judged against it |
| Industrial practice and standards (for example the IEEE test standards your flow uses) | Ties the work to deployment |
| Results at matching design scale and technology | Comparisons need like for like |
| Your earlier papers and posters | State what changed |
| AI-based test work, if you use AI | Name the model and data, as the AI tracks expect |

## Pitfalls

- Comparing coverage numbers measured on different fault models.
- A claim of novelty against only academic work when an industrial flow already does it.
- Omitting your own earlier ITC paper.

## Output

```text
[Closest prior method per claim] yes/no [Matched fault model and scale] yes/no [Own earlier work cited] yes/no [Duplicate-submission check] clear/<issue>
```

## Reverify each cycle

- Whether the next call adds blind review or an anonymization rule.
