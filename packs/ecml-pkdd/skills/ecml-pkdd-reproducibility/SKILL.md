---
name: ecml-pkdd-reproducibility
description: Use when making an ECML PKDD paper reproducible: repositories for code and data, anonymous links during review, versions that match the paper, proprietary data alternatives, and the AI-use record. Does not certify results.
---

# ECML PKDD reproducibility

## What the call says

The 2026 call strongly encourages "best practices of Reproducible Research", that is, releasing data and software so others can reproduce the reported results. It suggests Dataverse, OpenML, figshare or Zenodo for data, and GitHub, Bitbucket or figshare for code, preferably with a DOI. It adds that if code or data change after publication, readers should still reach the version used in the paper.

The ADS track repeats this and accepts partial releases (anonymised data, example code) or experiments on public datasets when proprietary limits apply. It is encouragement, not a checklist that is scored.

## During review, stay anonymous

The call strongly encourages anonymous code and data, for example an anonymous GitHub repository or a shared folder, and says the double-blind rules apply to links that reveal identity. Use an anonymiser, strip author names from commit metadata, and do not link a personal or lab account.

Up to 10 MB of additional material, such as proofs, data or source code, can be uploaded with the submission. Reviewers may look at it at their discretion, so it is a convenience, not evidence they must read.

## What to ship

```text
README.md        one command to reproduce each table and figure
environment.yml  or requirements.txt with pinned versions
configs/         every hyperparameter file used in the paper
data/            small data, or scripts that fetch public data
results/         raw outputs the figures were made from
```

State random seeds, hardware and run time. If a number cannot be reproduced exactly, say what tolerance to expect.

## Data you cannot share

For proprietary or private data, give a synthetic or public stand-in, describe the schema, and explain what is withheld. The ADS call names these as acceptable.

## Version discipline

Tag the commit that produced the paper. After acceptance, archive that tag with a DOI so a later change does not break the paper's claims.

## Record the AI involvement

The call requires a declaration of generative AI use in writing. Keep a short log of what tools touched code or text, so that the statement is accurate.

## Output

```text
[Anonymous repo during review] link works without login: yes/no
[Commands reproduce] tables <n/n> figures <n/n>
[Versions pinned] yes/no [Seeds stated] yes/no
[Unshareable data] stand-in provided: yes/no / not applicable
```

## Reverify each cycle

- Repository suggestions, the size allowance for extra material and the AI wording.
