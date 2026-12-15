---
name: itc-camera-ready
description: Use when preparing an accepted ITC paper: the IEEE Xplore approval steps sent directly to authors, IEEE-approved templates, the slides delivered on site and the absence of a stated camera-ready date or final page limit in the calls. Does not state them.
---

# ITC camera-ready

## What the calls state

Read on 2026-12-15 from https://www.itctestweek.org/itc-authors-page-2/ and the 2027 call PDF.

- "For an accepted paper, please follow the approval steps for inclusion in the IEEExplore database. These were sent directly to the authors."
- Paper templates approved by IEEE are linked on the authors page. Length: 6 to 10 pages for regular papers and 3 to 5 pages for short industrial practice papers, including references.
- Slides: ".pptx PowerPoint format is the preferred for the presentations. Slides are collected on-site at the conference desk and must be delivered at least three hours before the session."

The pages give no camera-ready date, no copyright procedure, no AI-use rule and no author-list rule for the final version. Use the acceptance email and the IEEE steps.

## Checklist

1. Apply the reviewer points.
2. Follow the IEEE Xplore approval steps from the email, including the forms.
3. Use the IEEE-approved template and confirm the page limit in the email.
4. Verify every reference.
5. Prepare slides in .pptx and plan to hand them in at least three hours before the session.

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
[Reviewer points applied] yes/no [IEEE Xplore steps done] yes/no [Pages] <n> [Sweep clean] yes/no [Slides in .pptx] yes/no
```

## Reverify each cycle

- The approval steps email and the final length.
