---
name: esorics-camera-ready
description: Use when preparing an accepted ESORICS paper: Springer LNCS proceedings, and no camera-ready date, page extension, copyright or registration rule in the call text. Reports blockers. Does not edit.
---

# ESORICS camera-ready

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ESORICS-2026.

- "The symposium proceedings of ESORICS-2026 will be published by Springer in the Lecture Notes in Computer Science series (LNCS)."
- The text read gives no camera-ready deadline, page limit for the final version, copyright form or registration rule. Take them from the acceptance email.
- The call links Springer's Instructions for Authors of Proceedings; that page was not read for this skill.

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
[ESORICS camera-ready] ready / blocked by <items>
[Springer instructions followed] yes/no [Deadline from acceptance email] <date> [Reviewer points applied] yes/no
```

## Reverify each cycle

- The acceptance email and the Springer page.
