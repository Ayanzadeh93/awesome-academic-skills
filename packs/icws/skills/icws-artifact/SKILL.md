---
name: icws-artifact
description: Use when preparing the optional ICWS research artifacts: the compressed file uploaded in the EasyChair artifact field, the PDF description with links, user guide and environment, anonymization, and the absence of badges or a separate evaluation round in the call. Does not run the artifact.
---

# ICWS artifact

## What the 2026 pages state

Artifacts are optional and are submitted "alongside their manuscript" through the EasyChair field "Artifact evaluation materials". Read on 2026-12-15 from https://services.conferences.computer.org/2026/info-for-authors/. The pages describe no separate artifact evaluation committee, no badges and no post-acceptance artifact deadline. The aim is to help reviewers "better assess the quality and reproducibility of the reported results".

## What goes in the compressed file

| Part | Content |
|---|---|
| Artifact PDF | Required. IEEE style, no page limit, not published |
| Access and links | A stable link to the public repository, if the materials are not in the file |
| User guide | Clear documentation and a step-by-step guide to run the code and reproduce the results in the paper |
| Environment | Hardware and software dependencies, with executable containers such as Docker encouraged |
| Data and methods | Origins, collection methods, metadata, where applicable |
| Assessment | How to interpret the results |
| System requirements | Special hardware such as GPUs or cloud services. If replication is costly, a simplified setup to verify basic executability |

## Anonymity

The document, artifacts and repository links must be fully anonymized, for example with Anonymous GitHub or by removing author metadata.

## Checklist

1. Fresh-machine run of the guide.
2. Each table and figure in the paper mapped to a script.
3. Metadata cleaned from every file (names, paths, git history).
4. A reduced setup if the full one is costly.
5. License choice recorded for the deanonymized release.

## Output

```text
[Artifact PDF] yes/no [Fresh-run passed] yes/no [Metadata cleaned] yes/no [Reduced setup] yes/no/n.a.
```

## Reverify each cycle

- Whether the next call keeps artifacts optional or adds badges.
