---
name: issre-reproducibility
description: Use when preparing ISSRE results for repeatability: the call encourages transparency, reproducibility and replicability, disclosure of data, and artifact evaluation for accepted papers with badges. Lists what to release. Does not host files.
---

# ISSRE reproducibility

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ISSRE2026.

"The ISSRE conference encourages authors of all three categories of research track papers to follow the principles of transparency, reproducibility, and replicability. Authors are encouraged to disclose data to increase reproducibility and replicability. Should the paper be accepted, the authors will have the opportunity (and are encouraged to) submit artifacts to the Artifact Evaluation (AE) track ... [to] earn badges that will be displayed on your papers in the conference proceedings."

- The topic list includes "public datasets, benchmark suites, reproducibility packages, and replication/negative-result studies".
- TAR: making a tool publicly available "is strongly encouraged"; artefact papers cover a working copy of the software and experimental data sets.

## Checklist (advice)

| Item | Aim |
|---|---|
| Code and scripts | Build and run instructions |
| Data | Released, or the reason it cannot be |
| Environment | Container or pinned versions |
| Claims | Which table or figure each script produces |
| Archive | A long-term repository with a DOI |

## Output

```text
[Data disclosed or reason given] yes/no [Archive with DOI] yes/no [AE planned] yes/no
```

## Reverify each cycle

- The reproducibility paragraph and the AE track page.
