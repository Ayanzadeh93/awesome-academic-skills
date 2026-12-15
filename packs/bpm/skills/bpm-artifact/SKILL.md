---
name: bpm-artifact
description: Use when preparing a BPM artifact: the call has no artifact-evaluation committee, but asks for artifact links in the manuscript and awards an Artifacts Available badge for DOI-archived artifacts in the camera-ready. Covers prototypes, datasets and study instruments. Does not claim a Functional or Reusable badge.
---

# BPM artifact

## What exists and what does not

The 2026 call describes no artifact-evaluation committee and no Functional or Reusable badges. It describes one badge: "Artifacts Available", for accepted papers whose research artifacts or datasets are on a publicly accessible archival repository with a DOI. The badge follows the ACM artefacts guidelines and appears in the camera-ready version. The artifacts must be relevant to the study and add value beyond the text, but need not be complete in the sense of including every component. Read on 2026-12-14 from https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/.

Do not describe your artifact as "evaluated" or "reusable" in a BPM paper, because no committee awards that.

## What counts as an artifact

The call names prototypes, interview protocols, questionnaires and datasets used in or produced by the empirical evaluation.

## Contents by track

| Track | Typical artifact |
|---|---|
| I | Implementation of the algorithm, benchmark models, proof assistant files if any |
| II | Prototype or tool, event logs or generators, evaluation scripts, raw results |
| III | Interview protocols, questionnaires, coding schemes, anonymised datasets, analysis scripts |

## At submission

Put the artifact in an anonymised repository and link it in a "Data availability" or "Reproducibility" subsection. If you cannot share, say why in the manuscript, for example a privacy restriction or a non-disclosure agreement. That statement may be removed in the final version.

## After acceptance

| Step | Action |
|---|---|
| Archive | Deposit in a repository that assigns a DOI, such as Zenodo or Figshare |
| Licence | CC0 or CC-BY 4.0 for data, an open-source licence for code |
| Link | Add the DOI to the camera-ready, so the badge can be applied |
| Version | Tag the version that the paper reports |

## README structure

1. What the artifact is and the paper sections it supports.
2. Requirements and installation.
3. A quick test with expected output.
4. How to reproduce each table or figure.
5. Data description, provenance and licence.
6. Limits and known issues.

## Output

```text
[Artifact types] <list> [Anonymous link in the manuscript] yes/no/n.a.
[Reason stated if not shared] yes/no/n.a. [DOI archive for the final version] <id or none>
[Licence] <name> [Claims about evaluation avoided] yes/no
```

## Reverify each cycle

- Whether the call adds artifact evaluation or more badges.
