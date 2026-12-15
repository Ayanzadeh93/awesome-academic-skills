---
name: cp-camera-ready
description: Use when preparing the CP camera-ready: LIPIcs proceedings, the 7 May 2026 deadline as a template, restoring identity, adding the archived artifact link and checking the AI rule. Does not state a camera-ready page limit, which the call does not give.
---

# CP camera-ready

## What the 2026 call states

- Camera-ready due 7 May 2026, 11pm AoE.
- Accepted papers appear in the proceedings published by LIPIcs and follow its author instructions. The proceedings were to be available at the time of the conference.
- Both full and short papers get time for presentation.
- AI policy: no AI-generated text outside the experimental setup, editing and polishing of author-written text allowed, and AI systems cannot be authors or citable sources.

Read on 2026-12-14 from https://satlive.org/2026/01/20/cp26-cfp.html. The call text gives no page limit for the camera-ready, no licence statement and no presenter rule, so use the acceptance instructions and the LIPIcs author instructions.

## Checklist

1. Apply reviewer points that you can, in the body.
2. Switch the LIPIcs options from the anonymous version to the final one, and restore authors, affiliations and acknowledgments.
3. Replace the anonymous mirror link by a persistent archive link with a version tag.
4. Fill in the metadata, such as keywords, classification and funding.
5. Check every reference.
6. Run the sweep.
7. Plan the talk and registration.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext "$F" - | grep -n 'anonymous\.4open\.science' && echo "LOOK: anonymous link still present"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Greyscale and inclusive description

The call asks that papers are readable in grey scale and that descriptions are inclusive. Check the final PDF in grey scale, since reviewers' comments may have led you to add colour.

## Output

```text
[Final PDF built with LIPIcs final options] yes/no [Identity restored] yes/no
[Anonymous link replaced] yes/no/n.a. [Metadata complete] yes/no
[References verified] yes/no [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date, the proceedings and presenter instructions.
