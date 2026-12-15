---
name: iswc-submission
description: Use when auditing the final ISWC PDF: dual anonymous format with no authors on page one, anonymized file name and properties, 15 pages excluding references in LNCS, a Supplemental Material Statement, and an abstract registered first. Reports blockers before desk rejection. These are the 2024 rules. Does not edit.
---

# ISWC submission

## The rule in one paragraph

Submit through EasyChair; "pre-submission of abstracts is a strict requirement". English, PDF or HTML, Springer LNCS style, at most 15 pages excluding references. Dual anonymous: "The first page, on which the paper body begins, should include the title and abstract but not names or affiliations of the authors"; remove identifying information "from file names and ensure document properties are also anonymized"; cite own work in the third person; "Remove references to funding sources and/or acknowledgments." Include the Supplemental Material Statement at the end and authorize the organizer's plagiarism check. "Papers that exceed the page limit, violate the style, or show any kind of plagiarism will be rejected without review." Read on 2026-12-15 from the ISWC 2024 Call for Research Track Papers (https://iswc.umbc.edu/call-for-research-track-papers/), the latest full call that could be read. These are the 2024 rules. The ISWC 2026 call pages (https://iswc2026.semanticweb.org/#/calls) are a JavaScript shell that could not be read; the only 2026 facts used here come from the ISWC 2026 publicity post (https://mailman.zih.tu-dresden.de/groups/public/dl/2026/006883.html). The live call wins.

## Sweep

```bash
F=paper.pdf
ID='Surname|University|Lab|ProjectName'   # your names, affiliations, grants, project names
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (15 excluding references; count the reference pages yourself)"
echo "file name: $F  (must not contain your name)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Producer|Title|Subject|Keywords):' && echo "LOOK: Author must be empty and other properties anonymous"
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'acknowledg|funded by|grant no|our previous work|in our earlier' && echo "LOOK: acknowledgment or first-person self-citation"
pdftotext "$F" - | grep -niE 'Supplemental Material Statement' >/dev/null || echo "LOOK: no Supplemental Material Statement found"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- The LNCS template and whether the body stops at 15 pages before references.
- Identity in figures, links or the supplement.
- HTML submissions (use the call's HTML guide).

## Output

```text
[ISWC submission] ready / blocked by <items>
[Pages excl. refs] <n> of 15 [LNCS] yes/no [Anonymous: text, file name, properties] yes/no [Statement present] yes/no [Abstract registered] yes/no [Track] research/resource/in-use
```

## Reverify each cycle

- The page limit, the blind instructions and the format.
