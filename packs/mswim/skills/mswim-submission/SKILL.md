---
name: mswim-submission
description: Use when auditing the final MSWiM PDF: the call states only that papers are unpublished and submitted through the conference website, with no template, page limit or anonymity rule, so this sweep checks hygiene and tells you to confirm the rules on the official site. Reports blockers. Does not edit.
---

# MSWiM submission

## The rule in one paragraph

The EasyChair call, read on 2026-12-15 from https://easychair.org/cfp/MSWIM-2026, says papers must be unpublished and not under review elsewhere, and that submission is "via the conference website". It gives no template, no page limit for full or short papers and no statement on anonymity. The official site could not be read (expired certificate), so take those rules from it and from the submission system. The call also prints a registration deadline of 14 June 2026 "(extended)" beside a submission deadline of 1 June, so confirm the dates.

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the limit on the official site)"}'
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Producer):' && echo "LOOK: if review is anonymous, Author must be empty"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- The template, the page limit and whether review is anonymous.
- Simultaneous submissions elsewhere.
- Whether the paper is full or short.

## Output

```text
[MSWiM submission] ready / blocked by <items>
[Limits confirmed on official site] yes/no [Pages] <n> [Not under review elsewhere] yes/no [Full or short] full/short
```

## Reverify each cycle

- The official call for the format, anonymity and deadlines.
