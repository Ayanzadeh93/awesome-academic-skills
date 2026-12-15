---
name: icdcs-submission
description: Use when auditing the final ICDCS PDF: eleven pages including references and appendices, U.S. Letter, IEEE two-column 10pt, double-blind anonymization, and desk rejection for overlong or small-font papers. Reports blockers. Does not edit.
---

# ICDCS submission

## The rule in one paragraph

Read on 2026-12-15 from the ICDCS 2026 call for papers (https://icdcs2026.icdcs.org/calls/call-for-papers/) and the conference site (https://icdcs2026.icdcs.org/). These are the 2026 rules for the 46th ICDCS (Seoul, 22 to 25 June 2026); the ICDCS 2027 call could not be read from this environment. The next edition's call wins.

Submit through the EasyChair conference linked from the call page; the abstract is registered on the same date as the paper in 2026. "Each submission can have up to eleven (11) pages (including figures, tables, appendices, and references). Papers exceeding this page limit or with smaller fonts will be desk-rejected without review." The format is the IEEE 8.5" x 11" two-column template at 10pt. Review is double-blind: "The submission must not include author information", and preprints must have a different title and abstract. For each accepted paper "at least one author is required to pay a full author registration and attend the conference in-person".

## Sweep

```bash
F=paper.pdf
ID='Surname|University|Lab|ProjectName'   # your names, affiliations, grants, project names
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
P=$(pdfinfo "$F" | awk '/^Pages/{print $2}')
echo "pages $P (limit 11 including references and appendices)"
[ "$P" -gt 11 ] && echo "BLOCKER: more than 11 pages, desk rejection"
pdfinfo "$F" | awk '/^Page size/{print; if (($3+0)<611||($3+0)>613||($5+0)<791||($5+0)>793) print "LOOK: not U.S. Letter (612 x 792 pts)"}'
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):' && echo "LOOK: Author must be empty"
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'in our (previous|prior|earlier) (work|paper)|we previously|our earlier' && echo "LOOK: self-revealing citation wording"
pdftotext "$F" - | grep -niE 'acknowledg|funded by|grant no|github.com/|under review' && echo "LOOK: acknowledgment, repository link or status wording"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- The 10pt size and the IEEE conference template (the call desk-rejects "smaller fonts").
- Identity in figures, file names or the repository link.
- Whether the preprint title and abstract differ from the submission.
- Whether the abstract was registered.

## Output

```text
[ICDCS submission] ready / blocked by <items>
[Pages incl. references] <n> of 11 [US Letter] yes/no [IEEE 10pt template] yes/no [Anonymized] yes/no [Preprint title/abstract differ] yes/no/n.a. [Abstract registered] yes/no [Presenter able to attend] yes/no
```

## Reverify each cycle

- The page rule, the font rule and the submission site.
