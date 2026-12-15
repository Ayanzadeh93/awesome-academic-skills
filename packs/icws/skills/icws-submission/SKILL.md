---
name: icws-submission
description: Use when auditing the final ICWS PDF: IEEE two-column US Letter, page range by paper type with references extra, five to eight keywords, anonymity with no identity in text, figures, photos or links, a single PDF and the EasyChair submission. Reports blockers. Does not edit the paper.
---

# ICWS submission

## The rule in one paragraph

Submit a single PDF without embedded videos through EasyChair. The 2026 deadline was 8 March, extended and firm to 22 March. Use the IEEE two-column format on US Letter from the conference templates. Main content must be 7 to 10 pages for a regular paper, 4 to 6 for a short paper and up to 3 for WIP, counting text, footnotes, figures, tables and appendices, with additional pages for references. Include five to eight keywords. The review is double-blind: no names or affiliations, nothing identifying in "text, figures, photos, links, or other data", prior work in the third person or with blinded references. The authors list cannot change after the deadline, and no submission can be co-authored by a General Chair or Program Chair and a Congress General Chair or Congress Program Chair. Violations are desk-rejected. Read on 2026-12-15 from https://services.conferences.computer.org/2026/info-for-authors/. The cycle is closed, so these are the 2026 rules.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}'); main content must be 7-10 (regular), 4-6 (short) or <=3 (WIP) before the references"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Page size):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'github\.com/|gitlab\.com/|zenodo\.org/' && echo "LOOK: repository link, confirm it is anonymous"
pdftotext "$F" - | grep -niE 'keywords|index terms' || echo "LOOK: no keywords line found (five to eight required)"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

An empty `Author:` line and a page size of letter (612 x 792 pts) are what you want.

## What the script cannot see

- Where the main content ends and the references begin.
- Two-column IEEE style and unmodified margins.
- Whether the keyword count is five to eight.
- Whether figures and photos carry a name or logo.

## Form checklist

- Paper type matches the page count and content.
- Authors final, and no chair-conflict co-authorship.
- Not simultaneously submitted elsewhere.
- Optional artifact materials uploaded in the right field, anonymized.
- Preprint, if any, complies with the anonymity rules.

## Output

```text
[ICWS submission] ready / blocked by <items>
[Type and main pages] <type> <n> [IEEE two-column] yes/no [Keywords 5 to 8] yes/no [Identity strings] none/<list> [Single PDF] yes/no
```

## Reverify each cycle

- The page ranges, anonymization paragraph and the chair-conflict rule.
