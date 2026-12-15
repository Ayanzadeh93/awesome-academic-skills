---
name: caise-artifact
description: Use when packaging code, data, models and study instruments for a CAiSE paper. The 2027 call has no artifact-evaluation committee or badges, but asks for an Artifact Availability and Reproducibility Statement and anonymised repositories. Does not claim a badge.
---

# CAiSE artifact

## What exists

The 2027 call describes an Artifact Availability and Reproducibility Statement, requested at submission and taken into account by reviewers, and urges public sharing of datasets, source code and supplementary materials. It describes no artifact-evaluation committee, no badges and no artifact deadline. Read on 2026-12-14 from https://caise2027seville.org/calls/papers/. Do not say that your artifact was "evaluated" or "badged".

## At submission

| Item | Practice |
|---|---|
| Hosting | An anonymisation service such as Anonymous GitHub, as the call names |
| Contents | Source code, models, datasets or generators, scripts, instruments, raw results |
| README | Requirements, install, quick test, commands for each result |
| Statement | The availability and reproducibility paragraph, with the link |

## After acceptance

| Step | Action |
|---|---|
| Archive | A repository that assigns a persistent identifier |
| Licence | A licence that allows reuse |
| Version | A tag that matches the paper |
| Link | In the final version, near the evaluation |

## README structure

1. What the artifact contains and which paper sections it supports.
2. Requirements and installation.
3. A quick test with expected output.
4. Reproducing each table or figure with expected time.
5. Data description, provenance and licence.
6. Limits.

## Types of IS Engineering artifacts

| Artifact | What to include |
|---|---|
| Tool or platform | Source, build, a sample project, a demo script |
| Modelling language or ontology | Metamodel, files, examples, tooling |
| Knowledge base or model | Files, schema, update procedure, licence |
| Generative AI component | Model name and version, prompts, settings, evaluation set |
| Empirical study | Protocols, coding scheme, anonymised data, analysis scripts |

## Check before sharing

```bash
git status --short
git log --format='%an %ae' | sort -u        # authors in history
grep -R -n -i -E 'Surname|University of X|your-lab' . || echo "no identifying string found"
```

## Output

```text
[Anonymous link in the statement] yes/no [Identity search clean] yes/no
[Quick test and full commands in README] yes/no [Persistent archive after acceptance] <id or none>
[No claim of evaluation or badge] yes/no
```

## Reverify each cycle

- Whether the call adds artifact evaluation.
