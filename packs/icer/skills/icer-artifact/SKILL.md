---
name: icer-artifact
description: Use when releasing instruments, codebooks, course materials or software for an ICER paper, anonymously for review and openly after acceptance, with student privacy in mind. Does not claim an ICER artifact evaluation or badges exist.
---

# ICER artifact

## Position of the conference

The 2026 ICER call does not describe an artifact evaluation committee or badges, and reviewers are not asked to consult external resources. Do not claim ICER evaluated your artifact. Material you release is a service to readers, not part of the review.

## What to release

| Artifact | Notes |
|---|---|
| Instruments | Surveys, tests, interview protocols, with source and validation |
| Codebook and analysis scripts | The coding scheme with examples, and scripts for the quantitative analysis |
| Course or tool materials | State the licence and what students saw |
| Data | De-identified, or a schema and synthetic stand-in |
| Replication package | For replications, enough for a third team to repeat both studies |

## Student data

Computing education data are about learners, often minors, and ACM's policy on research involving human participants applies. Before release, check consent terms, what de-identification actually removes, and whether small cohorts make re-identification likely. If you cannot release the data, release the schema and scripts and say who may request access.

## During review

The call allows additional material only through an anonymous external resource, and reviewers need not read it. Keep the repository anonymous: no names, affiliations, contributors, course numbers, IRB or grant details. Do not link a personal page.

## After acceptance

Tag the version used in the paper, deposit it in a persistent repository, restore names and licences, and cite the identifier in the final version, which goes through ACM TAPS. The call does not require this, so treat it as good practice.

## AI tools in the study

If the artifact includes prompts or a language-model tutor, record the model name and version, access date, system prompt and settings, since outputs change. Provide recorded transcripts where consent and licence allow.

## Statement to include

```text
Materials: <persistent identifier>, version <tag>, licence <name>.
Not released: <items and reason, for example participant privacy>.
```

The block shows a form, not your facts.

## Output

```text
[Review link anonymous] yes/no [Persistent identifier after acceptance] <service>
[Licence] code/materials/data stated: yes/no
[Student data] released / schema only / withheld, reason <text>
```

## Reverify each cycle

- Whether the call adds an artifact track, badge or reproducibility statement.
