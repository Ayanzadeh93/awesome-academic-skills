---
name: mswim-camera-ready
description: Use when preparing an accepted MSWiM paper: the EasyChair call gives no camera-ready date, template, page limit, copyright or presenter rule, so this skill lists what to confirm and gives a hygiene sweep. Reports blockers. Does not edit.
---

# MSWiM camera-ready

## What the call states

The call, read on 2026-12-15 from https://easychair.org/cfp/MSWIM-2026, states no camera-ready date, template, page limit, publisher, copyright process, AI-use rule or presenter requirement. Take them from the acceptance email and the official site.

## Confirm in the acceptance email

| Item | Ask or read |
|---|---|
| Deadline | Camera-ready date |
| Format and limit | Template and page limit |
| Publisher process | Copyright or licensing form |
| Presenter | Who presents and registration deadline |
| Short papers | Whether their format differs |

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the limit in the acceptance email)"}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[MSWiM camera-ready] ready / blocked by <items>
[Rules from acceptance email] yes/no [Pages] <n> [Fonts embedded] yes/no [Reviewer points applied] yes/no
```

## Reverify each cycle

- The acceptance email and the official site.
