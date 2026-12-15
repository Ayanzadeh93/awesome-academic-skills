---
name: icws-supplementary
description: Use when deciding what extra material accompanies an ICWS paper: the page ranges include appendices, the only extra upload is the optional anonymized artifact document, and reviewers' reading of it is not stated. Does not trim the paper.
---

# ICWS supplementary material

## What the 2026 pages state

- Main content, "including all text, footnotes, figures, tables and appendices", is 7 to 10 pages for regular papers, 4 to 6 for short papers and up to 3 for WIP, with extra pages only for references. So appendices count.
- The only extra upload is the optional artifact material, a compressed file in the "Artifact evaluation materials" field with a PDF that describes the artifacts. It has no page limit, is used only in review and is not published in the proceedings. All of it must be anonymized.
- The pages do not say whether reviewers must read it. Treat the paper as the basis for the decision.

Read on 2026-12-15 from https://services.conferences.computer.org/2026/info-for-authors/.

## Where content goes

| Content | Place |
|---|---|
| The claim, method and main evidence | In the page budget |
| Proofs, full tables, extra datasets | Artifact PDF or repository, if not essential |
| Code and data | Anonymized repository linked from the artifact PDF |

## Pitfalls

- Moving an essential result into the artifact document.
- A repository link with a name in the path.
- An appendix that pushes a regular paper over 10 pages.

## Output

```text
[Paper stands without the artifact] yes/no [Main content pages] <n> [Artifact material anonymized] yes/no/n.a.
```

## Reverify each cycle

- Whether the artifact field is still optional and the page rules.
