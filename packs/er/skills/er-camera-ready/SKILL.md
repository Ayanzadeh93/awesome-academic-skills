---
name: er-camera-ready
description: Use when preparing an accepted ER paper: the 28 July 2026 camera-ready date, Springer LNCS proceedings, author registration by 9 August, an in-person presenter and the invitation to a Data & Knowledge Engineering special issue. The call gives no final page limit. Does not state one.
---

# ER camera-ready

## What the 2026 pages state

- Camera-ready papers were due on 28 July 2026 and author registration on 9 August 2026, two weeks after the 14 July notification.
- "ER 2026 is published and sponsored by Springer Verlag", and the papers are published in the LNCS series. Authors must use the LNCS style.
- Authors of selected papers will be invited to prepare a substantially revised and extended version for a special issue of Elsevier's Data & Knowledge Engineering.
- Posters and demos use the CEURART one-column format and are published at CEUR-WS.org. Their camera-ready date is 10 September 2026.

Read on 2026-12-15 from https://er2026.org/cfp.html, https://er2026.org/dates.html and https://er2026.org/cfdp.html. The pages give no final page limit, no copyright or consent form procedure, no AI-use rule and no rule on author lists. Use the acceptance email and the Springer author instructions.

## Checklist

1. Apply the reviewer and meta-review points.
2. Restore authors, affiliations, acknowledgments and project names, in LNCS form.
3. Confirm the page limit in the acceptance email, since the call states only the submission limits.
4. Sign the Springer forms when asked.
5. Register at least one author by 9 August. The call page gives no presentation rule for papers, so confirm the rule with the chairs.
6. Verify every reference.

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
[Reviewer points applied] yes/no [Authors restored in LNCS] yes/no [Page limit confirmed] <n> [Registered by 9 Aug] yes/no
[Sweep clean] yes/no [Special-issue invitation noted] yes/no/n.a.
```

## Reverify each cycle

- The camera-ready and registration dates, and any final page limit.
