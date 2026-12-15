---
name: cgo-supplementary
description: Use when deciding what goes in the 11-page CGO paper and what goes in anonymised supplementary material uploaded at submission. The call says reviewers are not required to read either. Notes an inconsistency in how the call describes appendices. Does not allow content outside the supplementary file.
---

# CGO supplementary material

## What the call says

- The paper has up to 11 pages of text, excluding bibliography. There is no page limit for references.
- Paper Types: "You can provide supplementary material as an appendix. The Appendix has no page limit and should be uploaded with the main paper submission. Reviewers are not required to read the Appendix and may do so at their discretion. In other words, papers must be self-contained without needing to read any material in the Appendix."
- Submission Guidelines: supplementary material may include proofs, additional experimental results and datasets. It must be uploaded at submission time, must be anonymised, and must not be included in the main submission text. "Any appendices should be submitted as supplementary material rather than included in the main submission PDF."

Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

The two passages read slightly differently. Follow the submission guidelines: upload the appendix as a separate anonymised supplementary file at submission time and keep the main PDF to the 11 pages plus references. Ask the program chairs if unsure.

## Placement table

| Material | Placement |
|---|---|
| Problem, idea, key algorithm, headline results | Main PDF |
| Complete evaluation summary and the main table or plot | Main PDF |
| Proofs of correctness, long case analyses | Supplementary file |
| Additional experimental results and per-benchmark tables | Supplementary file |
| Datasets | Supplementary file or an anonymous link |
| Source code | Anonymous link, and later the artifact |

## Rules

1. The main PDF stands alone.
2. Each supplementary section is referenced from the body with what it supports.
3. Anonymise the supplement: no names in files, metadata or paths.
4. Do not hide a limitation in the supplement.
5. Label the file as supplementary material.

## Check

```bash
unzip -l supplement.zip | head -50
unzip -p supplement.zip '*.tex' 2>/dev/null | grep -n -i -E 'Surname|University of X|your-lab' || echo "no identifying string in .tex files"
pdfinfo supplement.pdf 2>/dev/null | grep -E '^(Author|Creator):'
```

## Output

```text
[Main PDF pages excl. bibliography] <n>/11 [Appendix uploaded as supplementary file] yes/no
[Body supports every scored claim] yes/no [Supplement anonymised] yes/no
```

## Reverify each cycle

- Whether the appendix wording is consistent on the live call.
