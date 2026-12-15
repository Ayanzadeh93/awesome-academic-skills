---
name: alenex-submission
description: Use when auditing the final ALENEX PDF: the double-column macro, 10 pages excluding front matter, references and a marked appendix, no author names or affiliations, third-person self-citation, anonymous links, journal status on the front page and the EasyChair upload. Reports blockers. Does not edit.
---

# ALENEX submission

## The rule in one paragraph

Submit a PDF through EasyChair in the SIAM double-column format (the call says ALENEX uses the double-column macro, not the single-column one). The paper is at most 10 pages excluding front matter (title and abstract, which may sit on a separate first page), references and a clearly marked appendix. Review is "lightweight double-blind": no author names, affiliations or e-mail addresses at the start or in the body, self-references in the third person, and anonymous links for software and data. A paper under journal review states its status on the front page. Conflicts of interest with PC members are declared at registration. Read on 2026-12-15 from https://easychair.org/cfp/ALENEX26 (2026 edition).

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (10 pages excluding title/abstract, references and a marked appendix: count by eye)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Producer):' && echo "LOOK: Author must be empty and metadata must not name you"
pdftotext -l 2 "$F" - | grep -nE '@[A-Za-z0-9.-]+\.[a-z]{2,}' && echo "LOOK: e-mail address near the front"
pdftotext "$F" - | grep -nE '\b(we|our) (previous|earlier|prior) (work|paper)|in our (previous|earlier|prior)' && echo "LOOK: first-person self-reference"
pdftotext "$F" - | grep -niE 'github\.com/[A-Za-z0-9_-]+|dropbox\.com|drive\.google' && echo "LOOK: link may reveal the author, use an anonymous one"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- Whether the SIAM double-column macro was used.
- The exact page count of the main body.
- Whether the appendix is clearly marked.
- Identifying names inside figures, plots and repository history.

## Form checklist

- Abstract and paper registered by the deadline.
- Conflicts of interest declared.
- Journal-submission status on the front page if applicable.
- Supporting materials: which stay public if accepted.

## Output

```text
[ALENEX submission] ready / blocked by <items>
[Pages body] <n> [Double-column macro] yes/no [Blind: text, metadata, links] yes/no [Appendix marked] yes/no [Journal status stated] yes/no/n.a.
```

## Reverify each cycle

- The format, double-blind and page-limit lines.
