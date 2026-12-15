---
name: caise-camera-ready
description: Use when preparing the CAiSE 2027 camera-ready due 15 March 2027: Springer LNCS proceedings, identity restored, the AI usage statement, the archived artifact link and author registration by 20 March. Does not state a final page limit, which the call does not give.
---

# CAiSE camera-ready

## What the 2027 call states

- Camera-ready due 15 March 2027 (AoE). Author registration deadline 20 March 2027.
- Accepted papers are presented at CAiSE'27 and published in Springer's LNCS proceedings.
- The list of authors cannot change after the acceptance decision unless the Program Chairs and all involved authors approve.
- A Best Paper Award sponsored by Springer is given. A selection of best papers will be invited to submit enhanced versions to a special issue of the Elsevier Information Systems journal (the call says confirmation is pending).
- An AI usage statement is required.

Read on 2026-12-14 from https://caise2027seville.org/calls/papers/. The call text gives no page limit for the camera-ready, so use the instructions that come with the acceptance and the current LNCS template.

## Checklist

1. Apply reviewer points in the body.
2. Restore authors, affiliations and acknowledgments.
3. Update the artifact link to an archive with a persistent identifier and a version tag.
4. Update the AI usage statement to cover the final text and artifacts.
5. Check the author list. It must match the registration.
6. Check every reference.
7. Run the sweep.
8. Register by 20 March.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext "$F" - | grep -niE 'anonymous\.4open|anonymous github' && echo "LOOK: anonymous link still present"
pdftotext "$F" - | grep -niE 'AI usage|generative AI' >/dev/null || echo "LOOK: no AI usage statement found"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Journal invitation

If the paper is among the selected best papers, the call says an enhanced version may be invited for the special issue. That comes after the camera-ready, so do not delay the final version for it.

## Output

```text
[Identity restored] yes/no [Archive link and tag] <id> [AI usage statement updated] yes/no
[Author list matches registration] yes/no [Registered by 20 March] yes/no
[Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready and registration dates and the template version.
