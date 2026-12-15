---
name: ijcar-camera-ready
description: Use when preparing an accepted IJCAR paper: the page gives a 15 June camera-ready date and states no template, page extension, copyright or registration rule. Reports blockers. Does not edit.
---

# IJCAR camera-ready

## What the page states

Read on 2026-12-15 from the IJCAR 2026 page on the TABLEAUX site (https://tableaux-conf.github.io/web/ijcar-2026). That page states topics, the three constituent conferences, venue, program chairs, invited speakers and dates only. It states no template, page limit, anonymity rule, review criteria, rebuttal rule, artifact, talk or poster rule. The official FLoC page for IJCAR (https://www.floc26.org/ijcar) is a JavaScript shell that could not be read, so the full call text was not available and the live call wins.

- "Camera-ready: June 15, 2026".
- No final template, page limit, copyright or registration rule is on the page; take them from the acceptance email.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the limit in the acceptance email)"}'
pdfinfo "$F" | grep -iE '^(Author|Title):'
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

## Output

```text
[IJCAR camera-ready] ready / blocked by <items>
[Acceptance email instructions followed] yes/no [Deadline] <date> [Reviewer points applied] yes/no
```

## Reverify each cycle

- The acceptance email and the full call.
