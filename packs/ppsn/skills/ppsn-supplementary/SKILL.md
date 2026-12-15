---
name: ppsn-supplementary
description: Use when deciding what stays in the 14-page PPSN paper and what goes in a separately hosted supplementary document, as the 2026 site suggests, for example on Zenodo. The pages read give no appendix allowance. Does not allow extra pages.
---

# PPSN supplementary material

## What the site says

Papers have a page limit of 14 pages, excluding references. "If authors wish to include supplementary material, we suggest they host a separate document online (e.g., Zenodo) and cite it appropriately within the paper." The pages read give no appendix allowance and do not say whether reviewers must read supplementary material. Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/.

So the paper must stand alone, and the supplement is a cited, external document.

## Placement table

| Material | Placement |
|---|---|
| Problem, algorithm, theorem statements, main results | Paper |
| Proof ideas and the main plots or tables | Paper |
| Full proofs that do not fit | Supplementary document |
| Extra tables, per-instance results, extra plots | Supplementary document |
| Parameter tables beyond those the text needs | Supplementary document |
| Code, configurations, seeds, raw results | Archive |

## Rules

1. Do not assume reviewers read the supplement. The main claim is supported in the paper.
2. Cite the supplement in the text at the place where it matters, with its identifier.
3. Give the supplement a stable identifier, not a temporary link.
4. Label it clearly as supplementary material and give a version.
5. Do not use the supplement to extend the page count beyond the limit in spirit.

## Preprints and the licence

The Springer licence to publish allows only the Submitted Manuscript, the version before peer review, to be posted as a preprint. After publication, an acknowledgement and a link to the Version of Record must be included. Keep that in mind when you post the supplement and any preprint.

## Check

```bash
pdfinfo paper.pdf | awk '/^Pages/{print "total pages", $2}'
for p in $(seq 1 "$(pdfinfo paper.pdf | awk '/^Pages/{print $2}')"); do
  pdftotext -layout -f "$p" -l "$p" paper.pdf - | grep -qE '^ *(References|REFERENCES) *$' && echo "references heading on page $p"
done
```

The body must end by page 14 before the references. Open the PDF to confirm.

## Output

```text
[Body pages before references] <n>/14 [Paper stands alone] yes/no
[Supplement cited with a stable identifier] yes/no [Licence rules on preprints noted] yes/no
```

## Reverify each cycle

- Whether the next call gives an appendix allowance.
