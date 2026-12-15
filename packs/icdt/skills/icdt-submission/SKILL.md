---
name: icdt-submission
description: Use when auditing the final ICDT PDF: LIPIcs style, 15 pages excluding references for regular papers, no authors or acknowledgments, conflicts declared by the abstract date, and CMT upload. Reports blockers before desk rejection. Does not edit.
---

# ICDT submission

## The rule in one paragraph

Submit through Microsoft CMT (https://cmt3.research.microsoft.com/ICDT2027 for the 2027 edition) as a PDF in LIPIcs style, in English. Regular papers: at most 15 pages excluding references, a clearly marked appendix, no online appendices. Anonymized: "submitted papers must not list authors or affiliations, and must not include acknowledgments to funding sources, or other colleagues or collaborators", and own references are not distinguished. Database Theory in Action papers: 4 pages plus references, not anonymized, title starts "Database Theory in Action:". Conflicts of interest are entered by the abstract deadline; "Submissions with undeclared conflicts or spurious conflicts will be desk-rejected." Any AI use relevant to the conclusions is described. Read on 2026-12-15 from https://edbticdt2027.github.io/contents/ICDT_CFP.html.

## Sweep

```bash
F=paper.pdf
ID='Surname|University|Institute|ProjectName'   # your names, affiliations, grants, project names
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (15 excluding references; count the reference pages yourself)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):' && echo "LOOK: Author must be empty for a regular paper"
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'acknowledg|funded by|grant no|under submission|under review' && echo "LOOK: acknowledgment or submission-status wording"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- The LIPIcs class itself and the appendix being marked.
- Whether a self-citation is distinguishable from others.
- Conflicts entered in CMT.

## Output

```text
[ICDT submission] ready / blocked by <items>
[Track] regular/DTiA [Body pages excl. refs] <n> [Anonymous (regular)] yes/no [Conflicts declared] yes/no [AI use described] yes/no/n.a.
```

## Reverify each cycle

- The CMT link, the page limit and the anonymity paragraph.
