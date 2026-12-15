---
name: icws-reproducibility
description: Use when making an ICWS paper reproducible: the optional artifact materials uploaded with the submission, the PDF that describes them, anonymization of repositories, and what the artifact document must contain. Does not run the artifact.
---

# ICWS reproducibility

## What the 2026 pages state

"To promote rigorous evaluation and scientific integrity, we strongly encourage authors to submit research artifacts alongside their manuscript. While this is OPTIONAL in this year's congress, providing these materials enables reviewers to better assess the quality and reproducibility of the reported results." Read on 2026-12-15 from https://services.conferences.computer.org/2026/info-for-authors/.

- Upload: a compressed file in the optional "Artifact evaluation materials" field of the EasyChair submission page, containing a PDF that describes the artifacts. The materials may be in the file or on a persistent public repository such as Zenodo or GitHub, linked from the PDF.
- The document should give: access and links, a user guide with step-by-step instructions to run the code and reproduce the results, the environment (hardware and software dependencies, containers such as Docker encouraged), data and methods where applicable, how to interpret the results, and any system requirements. If full replication is costly or infeasible, give a simplified setup to verify basic executability.
- Format: the IEEE style of the conference, no page limit, used only for review and not included in the proceedings.
- Anonymity: document, artifacts and links must be fully anonymized, for example with Anonymous GitHub or by removing author metadata.

## Before submission

| Task | Why |
|---|---|
| Put code, configs and data pointers in a repository | The document links to it |
| Make an anonymous mirror | The review is double-blind |
| Write the step-by-step guide and run it on a clean machine | The call asks for it |
| Provide a reduced setup | For costly experiments or special hardware |

## Output

```text
[Artifact PDF written] yes/no [Anonymous mirror] yes/no [Clean-machine run] yes/no [Reduced setup documented] yes/no/n.a.
```

## Reverify each cycle

- Whether artifacts remain optional and the upload field name.
