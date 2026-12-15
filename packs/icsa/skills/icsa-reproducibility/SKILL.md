---
name: icsa-reproducibility
description: Use when making an ICSA paper verifiable: the open-science expectation, the anonymised artifact draft at submission, the later artifact submission, and what to record for studies with people or models. Does not certify results or award badges.
---

# ICSA reproducibility

## What the 2027 call states

The review criteria include verifiability and transparency, and the review instructions list reproducibility and open science. Accepted papers are expected to come with an artifact for the Artifacts Evaluation track. Read on 2026-12-10.

At submission, authors provide an anonymised artifact draft, or explain why they cannot, for example for privacy reasons or because of a non-disclosure agreement. The draft does not have to be executable. The call recommends anonymous.4open.science for anonymisation. Leakage of identity in artifacts does not lead to desk rejection, but do not rely on that.

## What goes in the draft

```text
README.md      what the artifact is, how it maps to the paper's tables and figures
data/          the data you can share, or a description of what you cannot
scripts/       analysis, coding or measurement scripts
protocol/      interview guide, survey, coding book, if used
environment    versions, hardware notes, a Dockerfile if the code runs
LICENSE
```

## Anonymity for the draft

- Use an anonymous mirror, not a personal repository.
- Remove names, institutions and project names from files, comments and licence headers.
- Check commit history and file properties.

```bash
git log --format='%an <%ae>' | sort -u
grep -RIiE 'surname|university of|lab' . | head
```

## If you cannot share

Say so in the paper and give the reason: privacy, a non-disclosure agreement or a proprietary system. Offer what you can, such as a schema, an anonymised sample, the protocol and the analysis scripts.

## Studies with people

Record the sample, recruitment, consent and ethics approval where it applies. Keep the instruments. If participants could be identified from the data, say how you protected them.

## Studies with models

If a language model is part of your method, record the model name and version, the access date, prompts and settings, because outputs change. Provide recorded outputs for reported runs where the licence allows.

## After acceptance

The later artifact submission need not be anonymised. The artifact track, summarised in `icsa-artifact`, suggests Zenodo, Figshare or Software Heritage for archiving. Plan the archive so the version matches the paper.

## Output

```text
[Artifact draft at submission] yes/no, anonymous: yes/no
[Absence explained in paper] yes/no/not needed [Mapping to tables and figures] yes/no
[Ethics and consent recorded] yes/no/not applicable [LLM settings recorded] yes/no/not used
```

## Reverify each cycle

- The open-science wording and the artifact track's archive rules.
