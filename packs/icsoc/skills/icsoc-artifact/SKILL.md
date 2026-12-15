---
name: icsoc-artifact
description: Use when preparing the ICSOC Artifact Evaluation paper for an accepted paper: an exactly 6-page LNCS paper titled "Artifact for ...", a Zenodo-style repository, instructions and licensing, Open Artifacts or Verified Artifacts recognition and the 2026 dates. Does not run the artifact.
---

# ICSOC artifact

## The 2026 call for artifacts

Authors of accepted main-track papers "are invited to submit a companion artifact description paper to the special Artifact Evaluation track". Accepted artifact papers are recognized as Open Artifacts or Verified Artifacts. Read on 2026-12-15 from https://icsoc2026.it.p.lodz.pl/call-artifacts.html.

| Item | Rule |
|---|---|
| Format | Springer LNCS, English, "exactly 6 pages" |
| Title | "Artifact for '{Original title of the main ICSOC paper}'" |
| Submission | 28 September, extended to 5 October 2026, 11:59 PM AoE |
| Notification | 25 October 2026 |
| Camera-ready | 7 November 2026 |
| Submission site | https://ae.nfdixcs.org/icsoc2026ae/, as given on the call page |

## What the paper must contain

- A link to a public repository, such as Zenodo, with a DOI or permanent link strongly encouraged.
- Clear documentation and a step-by-step guide on how to reproduce the results in the paper.
- Where applicable, the experimental setup with hardware and software dependencies, instructions to run the code, and containers (encouraged).
- Where applicable, data origins and methods of data collection (metadata and provenance for data artifacts).
- Licensing information. The call strongly advises open data licenses.
- Any additional requirements that may prevent reproducibility, such as cloud accounts or special hardware. For cloud work, give instructions to replicate the environment at minimal cost, locally or on free tiers. If the full environment is infeasible, provide a simplified setup that verifies basic executability and integrity and data artifacts that let reviewers check the results.

## How it is judged

On "the clarity of the instructions and the ability of the Artifact Evaluation Committee to verify the results reported in the original ICSOC paper". The committee may contact authors during review. Artifacts "must link to all relevant research materials for the accepted main-track papers, such as datasets, source code, and supplementary materials", in reputable persistent public repositories.

## Checklist

1. Fresh-machine or fresh-container run from the written steps.
2. A short run and a full run, with time and cost for each.
3. Every table and figure maps to a script.
4. License and DOI in place.
5. A 6-page paper, not more or less.

## Output

```text
[Title format correct] yes/no [Pages] 6 [Repository with DOI] yes/no [Fresh-run passed] yes/no [Low-cost path documented] yes/no/n.a.
```

## Reverify each cycle

- The dates, page count, title rule and submission site.
