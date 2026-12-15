---
name: issre-camera-ready
description: Use when preparing an accepted ISSRE paper: the 19 August camera-ready and registration deadline, IEEE Computer Society publishing and Xplore submission, and the absence of a template, copyright or presenter rule in the call text. Reports blockers. Does not edit.
---

# ISSRE camera-ready

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ISSRE2026.

- Camera-ready papers for all tracks were due 19 August 2026, and the author registration deadline was the same day.
- "The conference proceedings will be published by IEEE Computer Society Conference Publishing Services (CPS). Papers presented at the conference will be submitted for inclusion into IEEE Xplore and to all of the A&I (abstracting and indexing) partners (such as the EI Compendex)."
- "Papers presented at the conference": registration and presentation are conditions for inclusion.
- "Authors of accepted papers will be invited to submit an extended version of their work to a special issue of the Empirical Software Engineering (EMSE) journal (under negotiation as in previous editions of the conference)."
- The text read gives no template, page extension, copyright or AI-use rule; follow the CPS instructions in the acceptance email.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the CPS limit in the acceptance email)"}'
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

## Output

```text
[ISSRE camera-ready] ready / blocked by <items>
[CPS instructions followed] yes/no [Registered by deadline] yes/no [Fonts embedded] yes/no [Reviewer points applied] yes/no
```

## Reverify each cycle

- The CPS email and the registration date.
