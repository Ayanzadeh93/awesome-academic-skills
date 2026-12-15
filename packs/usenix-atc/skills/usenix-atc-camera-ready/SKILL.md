---
name: usenix-atc-camera-ready
description: Use when preparing an accepted USENIX ATC paper: shepherd review, 13 pages for full and 7 for short papers, embedded fonts, OCR, no page numbers, HotCRP certification of title, authors and abstract, consent to publish and the optional two-page artifact appendix. Reports blockers. Does not edit.
---

# USENIX ATC camera-ready

## What the instructions state

Read on 2026-12-15 from https://www.usenix.org/conference/atc25/instructions-presenters (2025 cycle; final PDF due Tuesday 3 June 2025).

- Coordinate with your shepherd so they can review before the deadline; conditional acceptance can still fail.
- Final papers: at most 13 pages (full) or 7 (short) excluding references; appendices do not count.
- Two-column, 10-point on 12-point leading, 7 by 9 inch text block, 0.33 inch column gap, US letter.
- "Embed all fonts", apply OCR so the PDF is searchable, suppress page numbers.
- Certify title, author order, affiliations and abstract in HotCRP so they exactly match the PDF; changes after ticking need a new tick.
- Each author signs the consent to publish form. Secure permission for third-party images, audio and video, even under Creative Commons.
- Embargo: papers are online to registered attendees before the conference and public from its first day; ask the Production Department to hold one.
- Passing artifact evaluation: add an artifact appendix of up to two pages.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (13 full / 7 short excluding references; appendices extra: count by eye)"
pdfinfo "$F" | grep -E '^Page size:' | grep -q -E '612(\.[0-9]+)? x 792' || echo "LOOK: page size is not US letter"
[ -z "$(pdftotext "$F" - | tr -d '[:space:]')" ] && echo "LOOK: no extractable text, OCR is needed"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

## Checklist

1. Shepherd's conditions met.
2. Names and affiliations restored; title, authors, abstract certified in HotCRP.
3. All authors signed the consent form.
4. Image and media permissions secured.
5. Presenter designated through the form in the acceptance email.

## Output

```text
[ATC camera-ready] ready / blocked by <items>
[Pages excl. refs] <n> [Fonts embedded] yes/no [OCR] yes/no [No page numbers] yes/no [HotCRP certified] yes/no [Consent signed] yes/no
```

## Reverify each cycle

- The deadline and the production requirements.
