---
name: icdt-reproducibility
description: Use when preparing an ICDT paper for checking: the call has no reproducibility or artifact policy, makes authors accountable for the manuscript, requires AI disclosure for artifacts behind the conclusions, and asks DTiA papers for pointers to tools and repositories. Does not host files.
---

# ICDT reproducibility

## What the call states

Read on 2026-12-15 from https://edbticdt2027.github.io/contents/ICDT_CFP.html.

- The text read has no reproducibility checklist, artifact track or data-availability statement for regular papers.
- Accountability: "Authors are, and will be held, accountable and responsible for any issues that undermine the integrity of the submitted work. As such, all authors have the responsibility to check the entire manuscript for mistakes, inaccuracies, fraudulent or incomplete data or references, unsupported conclusions, or any other problematic content". "Submissions in which integrity issues are found will be desk-rejected."
- AI-created artifacts behind the conclusions (conjectures, proofs, code, datasets, figures) must be described.
- Database Theory in Action: "clear pointers to all relevant previous publications, websites, tools, repositories, etc."

## What to check before submitting (advice)

| Item | Aim |
|---|---|
| Every definition used | Introduced before use |
| Every proof | Checked by a co-author who did not write it |
| Any code or data behind a claim | Described, and reachable without breaking anonymity |
| Figures | Each one reproducible from the stated data |

## Output

```text
[Proofs cross-checked by a second author] yes/no [AI use disclosed] yes/no/n.a. [Links anonymous (regular) or present (DTiA)] yes/no
```

## Reverify each cycle

- The accountability and AI paragraphs.
