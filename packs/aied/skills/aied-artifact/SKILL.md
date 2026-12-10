---
name: aied-artifact
description: Use when releasing code, tutoring systems, instruments or data for an AIED paper, anonymously for review and openly after acceptance, with learner privacy in mind. Does not claim an AIED artifact evaluation or badges exist.
---

# AIED artifact

## Position of the conference

The 2027 Main Track call permits links to an anonymised repository and an anonymised pre-registration, and says reviewers need not view them. It does not describe an artifact evaluation committee or badges. Do not claim AIED evaluated your artifact.

## What to release and how

| Artifact | Notes |
|---|---|
| Code and models | Pin versions, give the configuration and a command per result |
| Tutoring system or learning environment | A runnable demo or a recorded walk-through; say what content is licensed |
| Study instruments | Questionnaires, tests, interview guides, prompts and rubrics |
| Data | De-identified or synthetic where learner privacy requires it |
| Pre-registration | Anonymised during review, with the identifier restored later |

## Learner data and consent

The Societal area lists privacy, surveillance and data governance. Before releasing data, check what participants consented to, whether children are involved, and what de-identification actually removes. If you cannot release the data, release the schema, a synthetic stand-in and the scripts, and say who may request access and how.

## Licences and constraints

State the code licence. For educational content, state who owns it and whether it can be redistributed. For models, state weights and data restrictions. For language-model systems, record the model name and version, date, prompts and settings, since outputs change.

## For reviewers

During review the repository must be anonymous: no names, institutions or project names, including in the system's own interface and file headers.

## After acceptance

Tag the version used in the paper, deposit it in a persistent repository, restore names and licences, and cite the identifier in the camera-ready. The call does not require this, so it is good practice.

## Statement to include

```text
Code, instruments and data: <persistent identifier>, version <tag>, licence <name>.
Not released: <items and reason, for example learner privacy>.
```

The block shows a form, not your facts.

## Output

```text
[Review link anonymous] yes/no [Persistent identifier after acceptance] <service>
[Licence] code/content/data stated: yes/no
[Learner data] released / schema only / withheld, reason <text>
```

## Reverify each cycle

- Whether the call adds an artifact or open-science track.
