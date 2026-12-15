---
name: caise-supplementary
description: Use when deciding what stays in the 14-page CAiSE paper and what moves to linked supplementary material, given that the limit includes figures and appendices and only references are excluded. Does not allow extra pages, since the call gives none.
---

# CAiSE supplementary material

## What the call says

Papers "should not exceed 14 pages, excluding the references, but including all text, figures, and appendices". Papers beyond the page limit are desk rejected without review. Authors are urged to share artifacts such as datasets, source code and supplementary materials publicly, with an anonymised repository during review. Read on 2026-12-14 from https://caise2027seville.org/calls/papers/.

So appendices count toward the 14 pages. Only a linked repository adds material beyond the limit.

## Placement table

| Material | Placement |
|---|---|
| Problem, impact, method, contribution, central evidence | Body |
| Proof sketches, key definitions | Body |
| Long proofs, additional definitions | Linked supplement, with a body sentence that says what it shows |
| Extra tables and plots | Linked supplement |
| Datasets, interview protocols, questionnaires | Linked repository |
| Code, models, knowledge bases | Linked repository |
| Screenshots and detailed model listings | Linked repository |

## Rules

1. Count figures and any appendices inside the 14 pages.
2. The body supports every claim reviewers score. The call does not say that reviewers must read links.
3. Reference every linked item from the body, with its purpose.
4. Keep a manifest in the repository: file, purpose, paper section.
5. Anonymise: no names in file headers, paths, history or hosted pages.

## Length check

```bash
pdfinfo paper.pdf | awk '/^Pages/{print "total pages", $2}'
for p in $(seq 1 "$(pdfinfo paper.pdf | awk '/^Pages/{print $2}')"); do
  pdftotext -layout -f "$p" -l "$p" paper.pdf - | grep -qE '^ *(References|REFERENCES|Bibliography) *$' && echo "references heading on page $p"
done
```

The body, including figures and appendices, must end by page 14 before the references. Open the PDF to check.

## Anonymity check

Search the repository and the hosted pages for names and institution strings before linking.

## Output

```text
[Body pages incl. figures and appendices] <n>/14 [References excluded] yes
[Body supports every scored claim] yes/no [Linked material anonymised] yes/no
[Manifest present] yes/no
```

## Reverify each cycle

- The page limit and what it includes.
