---
name: icdt-camera-ready
description: Use when preparing an accepted ICDT paper: LIPIcs proceedings, authors keep their rights, at least one author registers and presents, and the ICDT lines of the call carry no camera-ready date. Reports blockers. Does not edit.
---

# ICDT camera-ready

## What the call states

Read on 2026-12-15 from https://edbticdt2027.github.io/contents/ICDT_CFP.html and https://edbticdt2027.github.io/contents/important_dates.html.

- "The conference proceedings will appear in the Leibniz International Proceedings in Informatics (LIPIcs) series, based at Schloss Dagstuhl. This guarantees that the proceedings will be available online and free of charge, while the authors retain the rights over their work."
- "At least one author of each accepted paper is expected to register at the conference and to present the paper."
- "Authors must be identifiable human beings. In particular, anonymous authorship is not permitted and Artificial Intelligence (AI) does not qualify as co-author."
- The ICDT part of the dates page lists no camera-ready date (EDBT lines do). Take it from the acceptance email.
- The call links the LIPIcs author instructions; that page was not read for this skill.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the LIPIcs limit in the acceptance email)"}'
pdfinfo "$F" | grep -iE '^(Author|Title):'
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

## Output

```text
[ICDT camera-ready] ready / blocked by <items>
[LIPIcs instructions followed] yes/no [Authors listed] yes/no [Registration and presenter planned] yes/no [Reviewer points applied] yes/no
```

## Reverify each cycle

- The camera-ready date, the LIPIcs page and the registration rule.
