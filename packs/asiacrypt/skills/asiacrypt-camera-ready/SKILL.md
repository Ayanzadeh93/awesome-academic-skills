---
name: asiacrypt-camera-ready
description: Use when preparing an accepted Asiacrypt paper: the LNCS proceedings version of at most 28 pages, the IACR copyright assignment, the guarantee to present and video recording, AI-use disclosure, the 14 September 2026 deadline and the student stipend. The call gives no detailed camera-ready procedure. Does not state one.
---

# Asiacrypt camera-ready

## What the 2026 pages state

- Camera-ready version due 14 September 2026.
- "The length of the proceedings version will be at most 28 pages using Springer's standard fonts, font sizes, and margins." The proceedings are published by Springer in the LNCS series.
- "Authors of accepted papers must complete the IACR copyright assignment form for their work to be published in the proceedings."
- "Authors of accepted papers must guarantee that their paper will be presented at the conference and agree that the presentations will be video recorded during the event."
- "Accepted submissions may not appear in any other conference or workshop that has proceedings."
- "The final published version of an accepted paper is expected to closely match the submitted version, without the supplementary material."
- The submission page says the submission server stays open "should you need to make changes or upload a final paper version".
- AI use: grammar, spell checking and basic editing are stated in an acknowledgement section. More extensive use is disclosed and described, with the tools' identities and a detailed summary of the assistance, in supplementary material or an appendix.
- Students whose papers are accepted and who present them themselves have their registration waived, and a limited number of stipends are available.

Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/callforpapers.php, papersubmission.php and aipolicy.php. The pages give no template link beyond LNCS, no author-instruction page for accepted papers and no date for the copyright form. Use the instructions sent with the acceptance.

## Checklist

1. Apply the reviewer and rebuttal commitments you made.
2. Restore author names, affiliations and acknowledgments, in LNCS format.
3. Add the AI-use statement if it applies.
4. Keep the content within 28 pages, references excluded as in the submission rule. Confirm with the acceptance email.
5. Complete the IACR copyright assignment form.
6. Register at least one author who will present.
7. Verify every reference.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (28 pages of content, references extra)"}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Rebuttal promises applied] yes/no [Authors restored] yes/no [Pages] <n> [Copyright form done] yes/no
[Presenter registered] <name> [AI statement] yes/no/n.a. [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date, the proceedings page limit and the presentation guarantee.
