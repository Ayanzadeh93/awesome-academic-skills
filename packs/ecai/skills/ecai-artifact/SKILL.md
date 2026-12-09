---
name: ecai-artifact
description: Use when releasing code, models or data for an ECAI paper, anonymously for review and publicly after acceptance. Does not claim an ECAI artifact evaluation or badges exist.
---

# ECAI artifact

## Position of the conference

The 2027 call asks, where reproducibility is relevant, for code, data and artefacts that support the results, and wants readers to have substantially the same material that reviewers saw, archived in a persistent repository. It does not describe an artifact evaluation committee or badges. Do not claim ECAI evaluated your artefact.

## For reviewers

Upload anonymised material with the submission, within the 50 MB supplement. Do not give a link that could change while reviewers read it; the call does not permit links whose purpose is to provide additional submission material.

## After acceptance

| Step | Why |
|---|---|
| Tag the version used in the paper | Readers must reach the reported version |
| Archive it with a persistent identifier | Required in spirit by the call |
| Restore names and licences | Review versions were anonymous |
| Link the identifier in the camera-ready | Lets readers find it |

## What a reader needs

- A README with one command per result.
- Pinned dependencies and hardware notes.
- The configuration files used for the paper's numbers.
- Instructions for downloading data or the scripts that build it.

## Licences and constraints

State the code licence. For models, state weights licence and data restrictions. For data, state source licences and consent terms, and what may be redistributed. If part is withheld, say what and why.

## Agents and language models

If the system calls a hosted model, record the model name and version, access date, prompts and settings, since outputs change. Provide recorded outputs for the reported runs where the licence allows.

## Statement to include

```text
Code and data: <persistent identifier>, version <tag>, licence <name>.
Not released: <items and reason>.
Generative AI used in the method: <system, version, role>, or none.
```

The block shows a form, not your facts.

## Output

```text
[Review bundle anonymous] yes/no [Archive] <service/identifier>
[Licences] code/data/model stated: yes/no
[Withheld items] <list with reason>
```

## Reverify each cycle

- Whether the call adds an artifact track or badge.
