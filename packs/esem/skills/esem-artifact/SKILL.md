---
name: esem-artifact
description: Use when preparing the artifacts of an ESEM paper: the call has no separate artifact evaluation track, so artifacts are shared and described through the Data Availability section, with a permanent identifier or a stable link. Does not state badges, which the call does not mention.
---

# ESEM artifact

## What the 2026 call states

The technical track call and the Open Science Policy page describe artifacts as part of the submission, not as a separate evaluation track. Authors describe them in the mandatory Data Availability section. I read no mention of artifact badges or a post-acceptance artifact review in these pages. Read on 2026-12-10 from https://conf.researchr.org/info/eseiw-2026/open-science-policy.

## What the artifact must support

The policy asks that open data include information on the data-processing steps or pipelines, and documentation, a README, describing how to run the analysis. The artifact should let a reader understand and reproduce the analysis.

## Open or partially open

| Condition | Requirement |
|---|---|
| Open | A permanent, distinct identifier, such as a DOI from Zenodo or Figshare, or a stable repository link |
| Partially open | Say explicitly what cannot be shared and why, and share what you can |

The policy encourages authors to think about which partial artifacts they are allowed to share and to share them.

## What to include

- The data you may share, in a stable format with a data dictionary.
- Analysis scripts or notebooks that regenerate each table and figure.
- Collection instruments: survey, interview guide, task description.
- For qualitative work, the coding schema, code definitions and examples, anonymised quotes and agreement calculations.
- Environment details: versions, hardware, a container if the analysis is code.
- A licence, such as CC BY for data.

## During review

Linked artifact repositories must omit author names and affiliations. The call refers to guidelines for submitting tools, data and code under double-anonymous review. Use an anonymous mirror during review, and swap in the archived identifier after acceptance.

## Tools and datasets as contributions

If the artifact is itself a contribution, such as a dataset or a tool, describe how it was built and validated in the paper, not only in the repository.

## If you want a badge

The pages I read describe none. If you need an artifact evaluation, check the call you are reading for a separate track, or consider a venue with one.

## Output

```text
[Identifier or stable link] <DOI or URL> [Condition] open / partially open
[README maps to each table and figure] yes/no [Pipeline described] yes/no
[Licence] <name> [Anonymous during review] yes/no
```

## Reverify each cycle

- Whether the call adds an artifact track or badges.
