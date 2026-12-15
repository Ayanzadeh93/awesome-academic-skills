---
name: icdcs-camera-ready
description: Use when preparing an accepted ICDCS paper: author registration first, then the camera-ready upload and IEEE copyright form, eleven pages with no extra pages, and titles and authors identical to the reviewed version. Reports blockers. Does not edit.
---

# ICDCS camera-ready

## What the call states

Read on 2026-12-15 from the ICDCS 2026 call for papers (https://icdcs2026.icdcs.org/calls/call-for-papers/) and the conference site (https://icdcs2026.icdcs.org/). These are the 2026 rules for the 46th ICDCS (Seoul, 22 to 25 June 2026); the ICDCS 2027 call could not be read from this environment. The next edition's call wins.

- Step 1: "Authors of an accepted paper must finish the author registration for the paper to be included in the proceedings. Each accepted paper requires at least one author registration. If you have multiple accepted papers, each of them must be registered and paid."
- Step 2: upload the final PDF and the IEEE copyright form at the camera-ready submission site; the page says to create an account, check the page limits, read the "Formatting Your Paper" and "Paper Validation" pages (not read for this skill), enter the paper details, add all authors, upload the PDF and complete the copyright form.
- "The titles and authors of camera-ready papers must be identical to those submitted for peer review. Revised paper titles must seek the Program Chairs' consent for main conference paper ... Deletion, addition or changing any author names or any order from any paper is not allowed. Failure to follow these requirements will result in the exclusion of the paper from the conference proceedings without a refund."
- Format: IEEE 8.5" x 11" two-column, 10pt, IEEE Conference template. Page limits: main conference paper 11, doctoral consortium paper 2, poster paper 4, demonstration paper 4, industry events paper 6, workshop papers per workshop. "No extra pages are allowed."
- Camera-ready deadline 14 May 2026 for the main conference and the companion events. Early-bird author registration closed 15 May 2026 (AoE).
- In-person presentation: "at least one of the original authors must attend ICDCS 2026 in person to present their paper" (see the oral skill). "Any no-show papers will be reported to the publisher and removed from the conference proceedings."

## Sweep

```bash
F=final.pdf
TITLE='exact reviewed title'
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
P=$(pdfinfo "$F" | awk '/^Pages/{print $2}')
echo "pages $P (11 for a main conference paper; no extra pages)"
[ "$P" -gt 11 ] && echo "BLOCKER: more than 11 pages"
pdfinfo "$F" | awk '/^Page size/{print; if (($3+0)<611||($3+0)>613||($5+0)<791||($5+0)>793) print "LOOK: not U.S. Letter (612 x 792 pts)"}'
pdftotext "$F" - | tr '\n' ' ' | grep -qiF "$TITLE" || echo "LOOK: reviewed title not found in the text"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

## What the script cannot see

- That the author list and order match the reviewed submission.
- Whether the author registration is paid and the copyright form is complete.
- The "Paper Validation" requirements.

## Output

```text
[ICDCS camera-ready] ready / blocked by <items>
[Author registration paid] yes/no [Title and authors identical to review] yes/no [Copyright form] yes/no [Pages] <n> of 11 [Deadline] <date>
```

## Reverify each cycle

- The camera-ready page, its formatting and validation links, and the deadline.
