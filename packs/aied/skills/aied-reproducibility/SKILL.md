---
name: aied-reproducibility
description: Use when making an AIED paper reproducible: an anonymised repository or pre-registration link, study instruments, data governance and privacy for learner data, and what reviewers are and are not required to look at. Does not certify results.
---

# AIED reproducibility

## What the 2027 call allows

The call asks that submissions be self-contained and does not accept appendices. In the interest of open science it permits:

- A link to an **anonymised repository** for code, data or study instruments.
- A link to an **anonymised pre-registration** of the study plan.

It adds that reviewers are not required to view these materials in making their recommendation. So the paper must stand on its own, and the links are a bonus.

## Make the paper carry the essentials

Because there is no appendix, put into the 14 or 8 pages what a reader needs to rerun or judge the work.

- The task, the data source and the unit of analysis.
- The model or system configuration, and for language models the model name, version, date and prompt template.
- The measures, instruments and scoring rules.
- The exclusion rules and how missing data was handled.
- The seeds, splits and how learners were separated across splits.

## A bundle for the repository link

```text
README.md        commands for each table and figure
environment      pinned versions and hardware notes
configs/         every parameter and chosen value
instruments/     questionnaires, tests, prompts, rubrics (anonymised)
data/            or a schema, a synthetic stand-in and the build scripts
results/         raw outputs behind the tables
LICENSE
```

## Learner data is not freely shareable

Student data raises privacy and governance questions that the Societal area names: privacy, surveillance and data governance. Do not post identifiable learner records. Share a de-identified or synthetic version, a schema and scripts, and say why the real data cannot be released, who may access it and under what agreement.

## Anonymity in the links

The submission is double-masked, so the repository must not carry your name, institution, lab or project name. Check commit metadata, file properties, comments and the licence header.

```bash
git log --format='%an <%ae>' | sort -u
grep -RIiE 'surname|university of|lab' . | head
```

## After acceptance

Archive the version used in the paper in a repository with a persistent identifier, restore names, and cite it in the camera-ready. The call does not state a requirement for this, so treat it as good practice.

## Output

```text
[Paper self-contained without links] yes/no
[Anonymous repo or pre-registration] yes/no [Commands per table] yes/no
[Learner data] shared de-identified / schema only / not shared, reason <text>
```

## Reverify each cycle

- The appendix rule and the anonymous repository and pre-registration wording.
