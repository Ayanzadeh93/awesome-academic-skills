---
name: soups-camera-ready
description: Use when preparing an accepted SOUPS paper: the final PDF deadline, 12 plus 20 page limits, embedded fonts, OCR, no page numbers, HotCRP title-author-abstract certification, the consent to publish form and permissions for third-party images. Reports blockers. Does not edit.
---

# SOUPS camera-ready

## What the instructions state

Read on 2026-12-15 from https://www.usenix.org/conference/soups2025/instructions-presenters (2025 cycle). Final PDFs were due Monday 9 June 2025 through the submission system, "a hard deadline. No extensions will be granted."

- At most 12 pages excluding acknowledgments, bibliography and appendices, and up to 20 pages in total including them; beyond 20 needs approval from the technical papers co-chairs.
- Use the SOUPS template and submit a PDF.
- "Embed all fonts", apply OCR so the PDF is searchable, and suppress page numbers.
- "Certify your final paper's title, author, and abstract in HotCRP." The PDF's title, author order, affiliations and abstract must exactly match the system. Changing anything after ticking the box needs a new tick.
- Each author signs the consent to publish form, which lets USENIX publish the paper and any slides, audio and video.
- Secure permission for copyright-protected images, audio and video, even under a Creative Commons licence.
- Embargo: papers are online to registered attendees before the symposium and public from its first day; ask the Production Department if you need an embargo.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (limit 20 including acknowledgments, bibliography and appendices)"
[ -z "$(pdftotext "$F" - | tr -d '[:space:]')" ] && echo "LOOK: no extractable text, OCR is needed"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext -f 1 -l 3 "$F" - | grep -nE '^[0-9]+$' && echo "LOOK: a bare number alone on a line may be a page number"
```

## Checklist

1. Reviewer points applied.
2. Title, authors and abstract in HotCRP equal the PDF, then the box ticked.
3. All authors signed the consent form.
4. Image and media permissions secured.
5. Presenter named through the Presenter Information form.

## Output

```text
[SOUPS camera-ready] ready / blocked by <items>
[Pages main/total] <n>/<n> [Fonts embedded] yes/no [OCR] yes/no [No page numbers] yes/no [HotCRP certified] yes/no [Consent signed by all] yes/no
```

## Reverify each cycle

- The deadline and the list of production requirements.
