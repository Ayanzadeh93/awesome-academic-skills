---
name: icst-reproducibility
description: Use when making an ICST paper reproducible: the anonymised replication package the 2027 call expects at submission, explaining its absence, archival after acceptance, and recording generative AI use. Does not certify results or award badges.
---

# ICST reproducibility

## What the 2027 call asks at submission

Submissions "must supply all information needed to replicate the results", and are expected to include or point to an anonymised replication package with the necessary software, data and instructions. The programme committee may consult these packages to resolve open issues. If a paper does not come with a package, the authors should comment on its absence. Read on 2026-12-10.

All artifacts associated with a submission, including replication packages and tools, must be anonymised, as part of double-blind review.

## What goes in the package

```text
README.md        purpose, commands for each table and figure
environment      Dockerfile or pinned versions, hardware notes
configs/         every parameter and tool setting
subjects/        pointers or scripts to fetch each subject at a fixed commit
results/         raw outputs and logs behind every table
scripts/         analysis, statistics, plots
LICENSE
```

State seeds, repetitions and time budgets. If a result cannot be reproduced exactly because of randomness, say what range to expect.

## Anonymity for the package

- Use an anonymous mirror, not a personal repository.
- Remove names, institutions and project names from files, comments and licence headers.
- Check commit history, file properties and Docker image labels.

```bash
git log --format='%an <%ae>' | sort -u
grep -RIiE 'surname|university of|lab' . | head
docker inspect <image> --format '{{.Config.Labels}}'
```

## If you cannot share

Say so in the paper and give the reason, for example a proprietary subject, a privacy restriction or a non-disclosure agreement. Offer what you can: a schema, a synthetic stand-in, scripts and the exact configuration.

## Language models in the method

The call's generative AI policy requires disclosure of AI-generated content. If an LLM is part of your technique, record the model name and version, access date, prompts and settings, since outputs change, and provide recorded outputs for reported runs where the licence allows.

## After acceptance

Accepted papers can go to the artifact evaluation track. Its criteria, summarised in `icst-artifact`, require a persistent archival repository with a DOI. Plan the archive so the version matches the paper.

## Output

```text
[Replication package at submission] yes/no, anonymous: yes/no
[Absence explained in paper] yes/no/not needed [Commands per table] yes/no
[Seeds and repetitions stated] yes/no [LLM settings recorded] yes/no/not used
```

## Reverify each cycle

- The replication package wording and the artifact track's criteria.
