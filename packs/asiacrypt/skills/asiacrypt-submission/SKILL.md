---
name: asiacrypt-submission
description: Use when auditing the final Asiacrypt PDF: Springer LNCS format, at most 28 pages before the references, page numbers, anonymity with no acknowledgments, fonts, the area choice, the COI declaration and the per-person submission limits. Reports blockers. Does not edit the paper.
---

# Asiacrypt submission

## The rule in one paragraph

The 2026 deadline was 21 May 2026, 11:59pm AoE. Submissions are at most 28 pages "excluding the references and auxiliary supporting material", in the Springer LNCS format with the default font sizes and margins unchanged, with page numbers (for example `\pagestyle{plain}`), as a PDF. LaTeX is strongly encouraged. The paper begins with a title, a short abstract and keywords, and all parts before the references count toward the limit. It must be anonymous: no author names, affiliations, acknowledgments or obvious references. Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/papersubmission.php. The cycle is closed, so these are the 2026 rules.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}'); find the page where the references start: pages before it must be <= 28"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Page size):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'acknowledg' && echo "LOOK: acknowledgments are not allowed in the submission"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdffonts "$F" | awk 'NR>2 && $2=="Type" && $3=="3"{print "Type 3 font (the page prefers Type 1): "$1}'
```

An empty `Author:` line is what you want.

## What the script cannot see

- Whether the LNCS class is unmodified (margins, font sizes).
- Whether page numbers print on every page.
- Whether the first 28 pages end where the references begin.
- Whether self-references reveal identity.

## Form checklist

- One of the 10 areas chosen (see the topic skill).
- COI entered for every program committee member with an automatic conflict: thesis advisor or advisee at any time; shared affiliation in the last 2 years; 2 or more joint works in the last 3 years; immediate family. Wrong or incomplete COI data may lead to rejection without consideration.
- PC members may submit one paper, two co-authored papers if at least one has a student co-author, or at most three if all have supervised student co-authors. Area chairs cannot submit to their own area.
- Not substantially duplicating work published or in parallel submission to a journal or another venue with published proceedings.
- Read the AI-tools policy linked from the page.

## Output

```text
[Asiacrypt submission] ready / blocked by <items>
[Pages before refs] <n>/28 [LNCS unmodified] yes/no [Page numbers] yes/no [Identity strings] none/<list>
[Acknowledgments removed] yes/no [Area chosen] <code> [COI complete] yes/no [AI policy read] yes/no
```

## Reverify each cycle

- The page limit sentence, the anonymity paragraph, the COI definitions and the PC submission limits.
