---
name: usenix-atc-submission
description: Use when auditing the final USENIX ATC PDF: US letter, two columns in a 7 by 9 inch block, 10-point type on 12-point leading, 12 or 6 pages, numbered pages, hyperlinked references, double-blind anonymity, the deployed-track exception and the AI attestation. Reports blockers. Does not edit.
---

# USENIX ATC submission

## The rule in one paragraph

Register the paper and a real abstract first; an empty abstract is rejected. Upload a PDF on US letter paper, text and figures inside a 7 by 9 inch block, two columns separated by 0.33 inch, 10-point Times Roman or Linux Libertine type on 12-point single-spaced leading. All pages are numbered and references are hyperlinked. Full submissions are at most 12 pages and short ones 6, including text, figures, tables and footnotes, with references and appendices extra. Review is double-blind: no identifying references, acknowledgments, repositories or direct contact with PC members, and no "reference removed" text. Papers violating the format "will not be reviewed", and ones not properly anonymized "may be rejected without review". Deployed-track papers withhold author names but need not anonymize anything else. The authors attest to the ethics and generative-AI statements in HotCRP and declare conflicts. Read on 2026-12-15 from https://www.usenix.org/conference/atc25/submission-instructions (2025 cycle). The live call wins.

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | grep -E '^Page size:' | grep -q -E '612(\.[0-9]+)? x 792' || echo "LOOK: page size is not US letter"
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (12 full / 6 short, references and appendices extra: count by eye)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Producer):' && echo "LOOK: Author must be empty and metadata must not name you or your institution"
pdftotext "$F" - | grep -niE 'acknowledg' && echo "LOOK: acknowledgments identify the authors"
pdftotext "$F" - | grep -nE 'reference removed|removed for blind' && echo "LOOK: forbidden placeholder text"
pdftotext "$F" - | grep -nE '\b(we|our) (previous|earlier|prior) (work|paper|system)|in our (previous|earlier|prior)' && echo "LOOK: first-person self-reference"
pdftotext "$F" - | grep -niE 'github\.com/[A-Za-z0-9_-]+|@[A-Za-z0-9.-]+\.[a-z]{2,}' && echo "LOOK: link or address may identify you"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- The 7 by 9 inch block, column gap, 10-point type and 12-point leading.
- Whether page numbers exist and references are hyperlinked.
- Whether the system name and title differ from any preprint.
- Identity in figures or repository history.

## Form checklist

- Abstract registered by the abstract deadline.
- Conflicts declared per the call's definition; no contact with PC members.
- Ethics attestation and generative-AI statement in HotCRP.
- Deployed systems track marked on the title page and the form, with its rationale, if used.
- Note about earlier submissions, if any.

## Output

```text
[ATC submission] ready / blocked by <items>
[Pages body] <n> [US letter] yes/no [Blind: text, metadata, links] yes/no [Preprint title/system name differ] yes/no/n.a. [AI and ethics attestations] yes/no
```

## Reverify each cycle

- The formatting, anonymizing and deployed-track paragraphs.
