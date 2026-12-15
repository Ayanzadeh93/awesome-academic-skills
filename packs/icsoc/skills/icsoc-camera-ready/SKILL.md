---
name: icsoc-camera-ready
description: Use when preparing an accepted ICSOC paper: full papers up to 15 pages and short papers at most 8, Springer LNCS camera-ready instructions, an identified presenting author registered by the camera-ready date, and LNCS proceedings. Does not state AI or copyright procedures that the call omits.
---

# ICSOC camera-ready

## What the 2026 call states

- "Papers accepted as full papers may have a length of up to 15 pages (including abstract, figures and references)." Some papers may be accepted as short papers, "limited to a maximum of 8 pages".
- "The final submission should be formatted according to Springer's LNCS Camera-ready instructions."
- "For each accepted paper, at least one author must attend the conference and present the paper. The deadline for identifying and registering this individual author is together with the camera-ready submission."
- "All accepted papers will be included in the Conference Proceedings published by Springer Verlag in the Lecture Notes in Computer Science (LNCS) series."
- The author list cannot change after the acceptance decision without the program chairs' approval.
- Dates (AoE): final notification 18 September 2026, camera-ready 27 September, author registration 4 October (moved from 27 September).

Read on 2026-12-15 from https://icsoc2026.it.p.lodz.pl/call-research-papers.html. The call gives no copyright-form procedure and no AI-use rule. Use the acceptance email and the Springer instructions.

## Checklist

1. Apply the reviewer points, and the revision commitments from an early round.
2. Format with the LNCS camera-ready instructions and restore the authors.
3. Check the page count: up to 15 for a full paper, 8 for a short paper.
4. Register the presenting author and report the name with the camera-ready.
5. Verify every reference.
6. Optional: prepare the artifact paper (6 pages) for the Artifact Evaluation track.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (15 full, 8 short)"}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Reviewer points applied] yes/no [Type and pages] <full or short> <n> [Presenting author registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date, the page limits and the presenter rule.
