---
name: ecir-reproducibility
description: Use when making an ECIR paper reproducible, or writing for the replicability track: anonymous code at review, permanent repositories, documented preparation, and the terms the ACM artifact badging guidelines define. Does not certify results.
---

# ECIR reproducibility

## Two meanings of the word

The replicability call asks authors to use the ACM Artifact Review and Badging terms. It treats replicability as a different team with the same experimental setup, and reproducibility as a different team with a different setup. Repeatability, the same team and the same setup, is not accepted as a paper. Use the terms consistently in your own text.

## For any ECIR paper

The full-paper call does not make code release mandatory. Reviewers still credit a paper they can trust, so give them what they need.

- State the collection, version and split.
- Give the exact baseline settings.
- Provide a command or script per table.
- Say what hardware and how long.

## For replicability papers

The call asks authors to upload software artifacts either to an anonymous repository linked in the submission, such as an anonymous GitHub mirror, or to EasyChair with the submission. The review criteria include whether code and datasets are available to reviewers at review time, whether shared material is in a permanent repository, whether the experiments are documented well enough for others, whether the paper and the shared material disagree, and whether the shared material is complete enough to replicate exactly.

## For resource papers

Reviewers ask whether the resource is available at review time, whether it is in a permanent repository, whether licensing is open enough for most academic and industry users, whether it is documented, whether there are tutorials or examples, and whether the paper and the release disagree. For data, they ask for loading tools, documented preparation stages, and a record of ethics procedures when people supplied the data. The call also encourages a maintenance plan and attention to bias in data, annotations or tool behaviour.

## A bundle that works

```text
README.md        one command per table and figure
environment      pinned versions, hardware notes
configs/         every hyperparameter grid and chosen value
data/            or scripts that rebuild it from public sources
runs/            run files and logs behind the tables
LICENSE
```

## Anonymity for double-blind tracks

Do not link a repository under your name in a double-blind submission. Use an anonymous mirror or the submission upload, and check commit metadata and file properties. Resource papers are single-blind, so named repositories are fine there.

## Permanent record

For accepted papers, deposit the version used in the paper in a repository with a persistent identifier, and cite it in the camera-ready.

## Output

```text
[Track] <name> [Artifacts at review] anonymous repo / upload / named (resource)
[Every table has a command] yes/no [Permanent repository] <service>
[Licence stated] yes/no [Paper and release agree] yes/no
```

## Reverify each cycle

- Where artifacts go for each track and which badging terms the call cites.
