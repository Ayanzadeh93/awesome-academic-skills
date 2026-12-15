---
name: iswc-camera-ready
description: Use when preparing an accepted ISWC paper: add authors and acknowledgments back, provide semantic annotations, publish supplemental material in a repository, register and present. The 2024 camera-ready date was 31 July. These are the 2024 rules. Reports blockers. Does not edit.
---

# ISWC camera-ready

## What the call states

Read on 2026-12-15 from the ISWC 2024 Call for Research Track Papers (https://iswc.umbc.edu/call-for-research-track-papers/), the latest full call that could be read. These are the 2024 rules. The ISWC 2026 call pages (https://iswc2026.semanticweb.org/#/calls) are a JavaScript shell that could not be read; the only 2026 facts used here come from the ISWC 2026 publicity post (https://mailman.zih.tu-dresden.de/groups/public/dl/2026/006883.html). The live call wins.

- Camera-ready papers were due 31 July 2024 (23:59 AoE).
- Identifying information, funding sources and acknowledgments "may be added to the final camera-ready version for publication".
- "Authors of accepted papers will be required to provide semantic annotations for the submission, which will be made available online. Details will be provided at the time of acceptance."
- Option 1 supplements "will not be automatically published": publish them in a repository (or arXiv for an extended version with proofs) and reference them in the camera-ready.
- "Accepted papers will be distributed to conference attendees and also published in the conference proceedings." "At least one author of each accepted paper must register for the conference and present the paper."
- Students "will be able to apply for funding to support their travel".

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the limit in the acceptance email)"}'
pdfinfo "$F" | grep -iE '^(Author|Title):'
pdftotext "$F" - | grep -niE 'zenodo|figshare|github.com|doi.org' >/dev/null || echo "LOOK: no repository or DOI link found for supplemental material"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

## Output

```text
[ISWC camera-ready] ready / blocked by <items>
[Authors and acknowledgments restored] yes/no [Semantic annotations provided] yes/no [Supplement published and referenced] yes/no [Registered, presenter named] yes/no [Reviewer points applied] yes/no
```

## Reverify each cycle

- The acceptance email for the annotation instructions and the date.
