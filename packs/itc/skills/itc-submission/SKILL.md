---
name: itc-submission
description: Use when auditing the final ITC PDF: IEEE template, up to 10 pages, an abstract of 100 words or fewer, author names, affiliations and e-mail on the submission, one or two topics, the AI appendix of up to 6 pages and the EasyChair upload. Reports blockers. Does not edit the paper.
---

# ITC submission

## The rule in one paragraph

Submit through EasyChair, linked from https://www.itctestweek.org/itc-authors-page-2/. The 2027 cycle has title and abstract due 5 March 2027 and the final PDF 9 April 2027. A submission includes the title, "name, affiliation, e-mail address of each author", the corresponding authors, one or two topics from the list or a description of your own, a complete paper of up to 10 pages and an abstract of 100 words or fewer entered online. Use the IEEE-approved templates. The authors page gives 6 to 10 pages including references for a regular paper and 3 to 5 for a short industrial practice paper. Submissions shorter than 4 pages are rarely accepted, and simultaneous submissions are "summarily rejected". AI-focused papers may add an appendix of up to 6 pages. Read on 2026-12-15 from the 2027 call PDF and the authors page. The 2026 call used the same structure with different dates, and the next edition's call wins.

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
P=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); echo "pages $P (regular 6 to 10 incl. references; short industrial 3 to 5; AI appendix up to 6 extra)"
[ "$P" -lt 4 ] && echo "LOOK: under 4 pages, rarely accepted"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Page size):'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The calls do not require anonymity, so an author line is expected.

## What the script cannot see

- IEEE template compliance.
- Whether the abstract is 100 words or fewer.
- Whether the page count that includes references is within 6 to 10.
- Whether the work's status, contribution, novelty and significance are clear.

## Form checklist

- Topics chosen, one or two, or described.
- Corresponding authors named.
- Abstract entered in the form.
- Not under simultaneous review elsewhere and not accepted elsewhere.
- AI-focused paper: appendix of up to 6 pages, if used.

## Output

```text
[ITC submission] ready / blocked by <items>
[Pages incl. refs] <n> [Abstract <=100 words] yes/no [Authors, affiliations, e-mail entered] yes/no [Topics] <1 to 2>
[Duplicate check] clear/<issue> [AI appendix] yes/no/n.a.
```

## Reverify each cycle

- The length lines, the author-information requirement and the simultaneous-submission sentence.
