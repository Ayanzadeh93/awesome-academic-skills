---
name: dsn-submission
description: Use when auditing the final DSN PDF: IEEE two-column 10-point format, page limit by category with references excluded, a first page with title, paper type and a 150-word abstract, embedded fonts, anonymity and file size. Reports blockers. Does not edit the paper.
---

# DSN submission

## The rule in one paragraph

Submit on HotCRP (https://dsn27.hotcrp.com) by 2 December 2026 AoE, after the abstract on 25 November. Use the IEEE Computer Society 8.5 by 11 inch two-column camera-ready format with a 10-point font on 12-point single-spaced leading, from the LaTeX or Word templates linked on the call. The page limit is 11 pages for regular papers and 7 for experience reports and tool papers, counting everything except references, so the title block, appendices and figures count. As a single PDF, with all fonts embedded and a file size preferably under 15 MB. Papers over the limit, with smaller fonts or spacing, not anonymized, unoriginal or under submission elsewhere are "desk rejected without reviews". Read on 2026-12-15 from https://dsn2027-berlin.github.io/call-for-contributions/.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}'); pages before the reference-only pages must be <= 11 (regular) or 7"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Page size):'
ls -l "$F" | awk '{ if ($5 > 15*1024*1024) print "LOOK: file larger than 15 MB"; else print "size ok" }'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext -l 1 "$F" - | grep -niE 'regular|practical experience|tool' || echo "LOOK: paper type not found on page 1"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

An empty `Author:` line and a page size of letter (612 x 792 pts) are what you want.

## What the script cannot see

- Font size 10 on 12-point leading and the two-column template.
- That the abstract is at most 150 words.
- That reference pages hold no other text or figures.
- Whether acknowledgments, funding and file names reveal identity.
- Whether figures are readable in grayscale.

## Form checklist

- One category selected, matching the page count.
- Artifact intent and type declared, or none.
- COIs declared: shared institutional affiliation at submission, collaboration or publication in the last two years, advisor or advisee, relatives or close friends. Spurious conflicts "will be grounds for desk rejection".
- Title and authors final at the abstract deadline.
- AI use: if AI generated intellectual content, add an "AI Tool Usage" section of 1 to 2 paragraphs after the Acknowledgements. It does not count toward the page limit.
- Ethics statement where needed. No nondisclosure agreement forms.

## Output

```text
[DSN submission] ready / blocked by <items>
[Category and pages] <cat> <n> [Abstract <=150 words] yes/no [Fonts embedded] yes/no [Identity strings] none/<list>
[COI complete] yes/no [AI Tool Usage section] yes/no/n.a. [Ethics statement] yes/no/n.a.
```

## Reverify each cycle

- The page limits, format sentence, anonymization rules and the AI policy.
