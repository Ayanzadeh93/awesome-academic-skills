---
name: islped-camera-ready
description: Use when preparing an accepted ISLPED paper: the 15 June 2026 deadline, camera-ready instructions posted separately, ACM/IEEE proceedings, at least one full registration per paper, and the Industrial Design and Design Contest variants. The call gives no final page limit. Does not state one.
---

# ISLPED camera-ready

## What the 2026 pages state

Read on 2026-12-15 from https://islped.org/ and https://islped.org/2026/call-for-low-power-designs/.

- Camera-ready paper due 15 June 2026. The home page news item of 22 May 2026 says "Camera-ready submission instructions are now available" and the instructions page is the source for format and forms.
- Proceedings are ACM/IEEE. The Design Contest says "regular ISLPED papers still require at least one full registration per paper".
- Design Contest demo abstracts (2 pages) are published in the ACM/IEEE proceedings unless authors ask otherwise. Notification 14 June 2026.

The call for papers gives no final page limit, copyright procedure, AI-use rule or author-list rule. Use the camera-ready instructions page and the acceptance email.

## Checklist

1. Apply the reviewer points.
2. Restore authors and affiliations in the ACM template, following the instructions page.
3. Confirm the page limit in the instructions, since the call states only the submission limit of 6 plus 1.
4. Complete the copyright and rights forms.
5. Register at least one author with a full registration for the paper.
6. Verify every reference.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the limit in the camera-ready instructions)"}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Reviewer points applied] yes/no [Authors restored] yes/no [Page limit confirmed] <n> [Forms done] yes/no [Full registration] yes/no
```

## Reverify each cycle

- The camera-ready date and the instructions page.
