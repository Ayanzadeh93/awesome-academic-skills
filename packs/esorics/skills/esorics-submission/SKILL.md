---
name: esorics-submission
description: Use when auditing the final ESORICS PDF: single English PDF, 16 pages at 10 point and 20 at most with references and appendices, Springer LNCS template, anonymity optional, conflicts declared at submission, at most six papers per author. Reports blockers. Does not edit.
---

# ESORICS submission

## The rule in one paragraph

Submit through EasyChair (https://easychair.org/conferences/?conf=esorics2026). The paper is written in English and uploaded as a single PDF with 16 pages in length (using 10pt font) and 20 pages at most including references and appendices, in the Springer LNCS LaTeX or Word template. The paper must be intelligible without appendices. "Submissions are not required to be anonymous." Authors must "specify the Conflict of Interests at the time of submission". A single author may submit up to six papers, and papers must not substantially overlap with published or simultaneously submitted work. Read on 2026-12-15 from https://easychair.org/cfp/ESORICS-2026.

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
P=$(pdfinfo "$F" | awk '/^Pages/{print $2}')
echo "pages $P (at most 20 including references and appendices)"
[ "$P" -le 20 ] || echo "BLOCKER: more than 20 pages"
pdfinfo "$F" | grep -iE '^(Author|Title|Creator):'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- Whether the 16-page limit refers to the main text (the call does not say).
- The LNCS template and font size.
- Conflicts entered in EasyChair.

## Output

```text
[ESORICS submission] ready / blocked by <items>
[Total pages] <n> [Main text pages] <n> [LNCS template] yes/no [Conflicts declared] yes/no [Papers by this author] <n> of 6
```

## Reverify each cycle

- The page rule, anonymity statement and cap.
