---
name: ijcar-submission
description: Use when auditing the final IJCAR PDF: the page states no template, page limit or anonymity rule, so this sweep reports pages, fonts and unresolved markers and lists what to confirm in the full call. Reports blockers. Does not edit.
---

# IJCAR submission

## The rule in one paragraph

The IJCAR 2026 page states dates (abstract 6 February, paper 13 or 15 February 2026) and nothing on how to submit: no system, template, page limit, language, anonymity, conflict or ethics rule. Confirm all of them in the full call before checking the PDF. Read on 2026-12-15 from the IJCAR 2026 page on the TABLEAUX site (https://tableaux-conf.github.io/web/ijcar-2026). That page states topics, the three constituent conferences, venue, program chairs, invited speakers and dates only. It states no template, page limit, anonymity rule, review criteria, rebuttal rule, artifact, talk or poster rule. The official FLoC page for IJCAR (https://www.floc26.org/ijcar) is a JavaScript shell that could not be read, so the full call text was not available and the live call wins.

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (compare with the limit in the full call)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):' && echo "LOOK: if the full call requires anonymity, Author must be empty"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- Template, page limit and anonymity, none of which the page states.

## Output

```text
[IJCAR submission] ready / blocked by <items>
[Full call read] yes/no [Pages] <n> [Limit] <n> [Anonymity rule] <text> [Abstract registered] yes/no
```

## Reverify each cycle

- Everything above, from the full call.
