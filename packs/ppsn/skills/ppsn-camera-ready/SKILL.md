---
name: ppsn-camera-ready
description: Use when preparing the PPSN camera-ready due 12 June in the 2026 cycle: Springer LNCS volumes, the licence-to-publish rules on preprints and the Version of Record link, the poster requirement and registration. Does not state a camera-ready page limit, which the pages read do not give.
---

# PPSN camera-ready

## What the 2026 pages state

- Camera-ready papers due 12 June 2026 (AoE).
- Proceedings were published in the LNCS series by Springer in five volumes (LNCS 16985 to 16989).
- Under Section 4 of the Springer Licence to Publish Proceedings Papers, only the Submitted Manuscript, the version before peer review, can be published as a preprint, for example on arXiv. After publication, authors must include an acknowledgement and a link to the Version of Record on the publisher's site.
- All accepted papers are presented in poster sessions, in DIN A0 portrait format, and included in the proceedings.
- Springer's Code of Conduct and AI Authorship Policy apply.

Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/. The pages give no page limit for the camera-ready, so use the acceptance instructions and Springer's current guidelines. The 14-page limit applies to submissions.

## Checklist

1. Apply reviewer points in the body.
2. Update the supplementary archive and cite its final identifier.
3. Check every reference.
4. Fill in the Springer licence form, and read Section 4 before posting a preprint.
5. Run the sweep.
6. Register an author for the conference, since all papers are presented in person at the poster sessions.
7. Plan the DIN A0 portrait poster.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Preprints

Post the Submitted Manuscript only. If you posted a version after peer review before publication, check the licence terms with Springer. After publication, add the acknowledgement and the Version of Record link to your preprint page.

## Output

```text
[Reviewer points applied] yes/no [Supplement id final] <id> [Licence form signed] yes/no
[Preprint rules understood] yes/no [Author registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date and the licence terms.
