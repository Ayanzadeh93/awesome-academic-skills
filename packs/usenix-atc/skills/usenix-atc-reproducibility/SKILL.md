---
name: usenix-atc-reproducibility
description: Use when making a USENIX ATC paper reproducible: the call's higher value for released traces, data, code and tools, the optional artifact evaluation after acceptance and the Zenodo-style archive the artifact call prefers. Does not host files.
---

# USENIX ATC reproducibility

## What the pages state

Read on 2026-12-15 from https://www.usenix.org/conference/atc25/call-for-papers and https://www.usenix.org/conference/atc25/call-for-artifacts (2025 cycle).

- "We value submissions more highly if they are accompanied by clearly defined artifacts not previously available, including traces, original data, source code, or tools developed as part of the submitted work."
- Artifact evaluation is optional, runs after acceptance, and judges "the availability and functionality of artifacts ... along with the reproducibility of the paper's key results and claims". In 2024, 64% of accepted ATC papers took part.
- For availability, the artifact call prefers Zenodo (which assigns a DOI) or another long-term repository, not personal pages.
- Appendices in the paper may hold material that "may be of interest to some reviewers, such as algorithm details, proofs, and code snippets".

## Checklist (advice)

| Item | Aim |
|---|---|
| Code | Build instructions that work on a clean machine |
| Traces and data | Released or described, with anonymization |
| Scripts | One per figure or table |
| Environment | Container or exact versions, hardware stated |
| Claims | Which results the artifact reproduces and within what tolerance |
| Archive | Long-term repository with a DOI after acceptance |

## Output

```text
[Traces/code/tools releasable] <list> [Archive with DOI planned] yes/no [Scripts per figure] yes/no [Artifact evaluation planned] yes/no
```

## Reverify each cycle

- The artifact call and its dates.
