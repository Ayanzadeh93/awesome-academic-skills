---
name: bpm-camera-ready
description: Use when preparing the BPM camera-ready: Springer LNCS proceedings, identity restored, the Artifacts Available badge for a DOI archive, an author registered to present and the BPM Forum route. Does not state a final page limit, which the call does not give.
---

# BPM camera-ready

## What the 2026 call states

- Camera-ready due 13 June 2026 (AoE).
- Accepted papers are in the conference proceedings published by Springer in the LNCS series. At least one author must register and present the paper.
- All identifying information can be added back in the camera-ready version.
- Accepted papers with artifacts or datasets in a publicly accessible archival repository with a DOI receive an "Artifacts Available" badge included in the camera-ready version, following ACM's artefacts guidelines.
- A statement explaining why artifacts are not shared may be deleted in the final version.
- Authors are encouraged to self-archive, in line with Springer's copyright agreement, and the call recommends not archiving before the review ends.
- Best student paper: student papers must be presented at the conference by a student author to be eligible.

Read on 2026-12-14 from https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/. The call text gives no page limit for the camera-ready, so use the acceptance instructions and the Springer guidelines.

## Checklist

1. Apply reviewer points.
2. Restore authors, affiliations, funding and acknowledgments.
3. Replace the anonymous link by an archival repository entry with a DOI, and cite it.
4. Include the badge as instructed.
5. Update the AI disclosure if the use changed.
6. Run the sweep.
7. Register an author who will present. For the student award, a student author presents.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext "$F" - | grep -niE 'anonymous\.4open|anonymous github' && echo "LOOK: anonymous link still present"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Self-archiving

After acceptance you may post a preprint in line with Springer's agreement. Read the licence form before you sign.

## Output

```text
[Identity restored] yes/no [DOI archive cited] <id or none> [Badge placed] yes/no/n.a.
[Presenting author registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date, the badge rule and the presenter rule.
