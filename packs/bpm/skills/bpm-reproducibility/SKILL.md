---
name: bpm-reproducibility
description: Use when making a BPM paper reproducible under the conference's open science principles: artifact links in the manuscript, the reviewer form item on availability, the explanation if you cannot share, public repositories with licences and the Artifacts Available badge. Does not promise the badge.
---

# BPM reproducibility

## What the 2026 call says

- The conference encourages transparency, reproducibility and replicability, and the adoption of open data and open source, with anonymised and curated data disclosed.
- The review form includes an item asking whether the research artifacts (for example prototypes, interview protocols, questionnaires) or the datasets used in or produced by the empirical evaluation are available in a suitable form.
- Authors include links to private or public repositories in the manuscript, for example in a "Data availability" or "Reproducibility" subsection. The requirement does not apply to papers with neither an empirical study nor a prototype.
- Authors who do not share must say in the manuscript why it is not possible, practical or desirable, for example privacy or non-disclosure agreements. The statement may be deleted in the final version. Sharing is not mandatory for submission or acceptance, but committee members may use the information in their decision.
- Public repositories such as Zenodo, Figshare, GitHub or institutional archives are encouraged, under an open data license such as CC0 or CC-BY 4.0. Cloud services such as Dropbox or Google Docs are undesirable because links are volatile.
- Accepted papers with artifacts or datasets in a publicly accessible archival repository with a DOI receive an "Artifacts Available" badge in the camera-ready version, following ACM's artefacts guidelines. The artifacts must be relevant and add value beyond the text, but need not be complete.

Read on 2026-12-14 from https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/.

## For submission

| Item | Practice |
|---|---|
| Link | An anonymised repository, for example a tool such as Anonymous GitHub, or the anonymous sharing option of Zenodo or Figshare |
| Contents | Code, event logs or generators, scripts, instruments, raw results |
| README | How to run, expected outputs, software versions |
| Identity | Hard-coded paths, URLs and logins removed |
| Data protection | Anonymised and curated data, with consent for interview material |

## For the final version

Replace the anonymous link with an archival repository entry that has a DOI, and cite it. That is the route to the badge.

## Pin and test

Fix library and tool versions, record the machine and run the pipeline on a clean setup. Put raw outputs and the script that builds tables in the archive.

## Output

```text
[Data availability subsection in the manuscript] yes/no/n.a.
[Anonymous link works] yes/no [If not shared, reason stated] yes/no/n.a.
[Licence chosen] <CC0/CC-BY 4.0/other> [DOI archive for the final version] <id or none>
```

## Reverify each cycle

- The reviewer-form item, the badge rule and the repository guidance.
