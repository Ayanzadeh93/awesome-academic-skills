---
name: icsoc-submission
description: Use when auditing the final ICSOC PDF: Springer LNCS, 10 to 15 pages including references, double-blind with no identity in text, figures, photos or links, EasyChair submission, up to two focus areas and the reproducibility statement. Reports blockers. Does not edit the paper.
---

# ICSOC submission

## The rule in one paragraph

Submit through EasyChair at https://easychair.org/conferences/?conf=icsoc2026. The 2026 regular route had the abstract due 12 July (extended from 5 July) and the paper due 19 July (extended from 12 July), a hard deadline, 11:59 PM AoE. Format: Springer LNCS, English, 10 to 15 pages including references. Choose up to two focus areas. The review is double-blind: no author names or affiliations, and no identity in "text, figures, photos, links, or other data", with prior work in the third person. "Unformatted papers and papers beyond the page limit will be desk rejected without reviewing", and so are anonymity violations. The author list "cannot be changed after the acceptance decision is made unless approved by the Program Chairs". Read on 2026-12-15 from https://icsoc2026.it.p.lodz.pl/call-research-papers.html. The cycle is closed, so these are the 2026 rules.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
P=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); echo "pages $P (initial submission: 10 to 15 including references)"
[ "$P" -lt 10 ] || [ "$P" -gt 15 ] && echo "LOOK: outside the 10 to 15 page range"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Page size):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'github\.com/|gitlab\.com/|zenodo\.org/|osf\.io/' && echo "LOOK: repository link, confirm it is anonymous"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

An empty `Author:` line is what you want.

## What the script cannot see

- Whether the LNCS template is unmodified.
- Whether figures, photos or screenshots carry a logo or a name.
- Whether a repository link is anonymous.
- Whether the service-computing contribution is explicit.

## Form checklist

- Up to two focus areas chosen.
- Artifact Availability and Reproducibility Statement completed.
- Not under review or accepted at another archival venue.
- If a revision of an early submission, a 2-page appendix on reviewer comments is included.

## Output

```text
[ICSOC submission] ready / blocked by <items>
[Pages with references] <n> (10 to 15) [LNCS] yes/no [Identity strings] none/<list> [Repository anonymous] yes/no/n.a.
[Focus areas] <1 to 2> [Reproducibility statement] yes/no
```

## Reverify each cycle

- The page range, anonymity paragraph, the statement requirement and the dates.
