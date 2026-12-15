---
name: islped-submission
description: Use when auditing the final ISLPED PDF: ACM conference template on US Letter, up to 6 double-column pages plus one page of references only, double-blind anonymity, an abstract registration and the conflict list. Reports blockers. Does not edit the paper.
---

# ISLPED submission

## The rule in one paragraph

Submit through the ISLPED 2026 submission system. The 2026 abstract was due 11 March (extended from 9 March) and the full paper 18 March (extended from 16 March), 11:59 PM AoE. Use the ACM conference proceedings template on US Letter size: up to 6 pages double-column, plus 1 additional page for references only. The review is double-blind and submissions must be anonymous. Pick one of the four tracks. The industrial design track uses the same deadline. Read on 2026-12-15 from https://islped.org/2026/call-for-papers/ and https://islped.org/. The cycle is closed, so these are the 2026 rules.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
P=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); echo "pages $P (6 content pages plus 1 references-only page = at most 7)"
[ "$P" -gt 7 ] && echo "LOOK: more than 7 pages"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Page size):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'acknowledg|funded by|supported by|grant' && echo "LOOK: acknowledgments or funding text"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
P7=$(pdftotext -f 7 -l 7 "$F" - 2>/dev/null | wc -w); echo "words on page 7: $P7 (should be references only)"
```

An empty `Author:` line and a page size of letter (612 x 792 pts) are what you want.

## What the script cannot see

- That page 7 holds only references. Read it.
- ACM template compliance and margins.
- Whether anonymity holds in figures, schematics and die photographs.
- Whether the conflict list follows the definitions.

## Form checklist

- Track chosen.
- Conflicts declared: advisor or advisee forever, family forever, collaboration in the last 4 years, the same institution now or in the last 4 years, and any relationship that prevents objectivity. Ask the program chairs if unsure.
- Abstract registered before the paper deadline.
- Not submitted elsewhere. The HTML call does not restate a duplicate-submission rule, and the full call PDF I tried returned 404, so confirm with the program chairs.

## Output

```text
[ISLPED submission] ready / blocked by <items>
[Pages] <n>/6 plus references [ACM template, US Letter] yes/no [Identity strings] none/<list> [Page 7 references only] yes/no
[Track] <track> [Conflicts declared] yes/no
```

## Reverify each cycle

- The length line, the anonymity requirement and the conflict definitions.
