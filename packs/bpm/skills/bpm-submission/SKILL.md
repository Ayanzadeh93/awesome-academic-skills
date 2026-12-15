---
name: bpm-submission
description: Use when auditing the final BPM PDF and EasyChair entry: LNCS format, 16 pages including references and appendices, double-blind text and PDF metadata, one track, the data availability link and the student-paper mark. Reports blockers. Does not edit the paper.
---

# BPM submission

## The rule in one paragraph

Submit a PDF in Springer's LNCS format through EasyChair. The paper is in English and cannot exceed 16 pages including references and appendices. Each paper goes to exactly one track. Review is double-blind, so there are no author names or affiliations, no acknowledgments, and no identifying information even in the PDF metadata. Papers that allow identification of authors may be rejected at the PC chairs' discretion. The title page has a short abstract. Student papers must be marked in EasyChair to be eligible for the best student paper award. These are the 2026 rules, read on 2026-12-14 from https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/.

## Sweep

Set `A` to strings that identify you, your tool or your institution.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|ToolName|github.com/yourname'; LIMIT=16
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}')
echo "pages $n (limit $LIMIT including references and appendices)"
[ "$n" -gt "$LIMIT" ] && echo "OVER: more than $LIMIT pages"
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|tool|study)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdftotext "$F" - | grep -noE 'https?://[^ )]+' | grep -viE 'anonymous|zenodo|figshare' && echo "LOOK: link that may identify"
pdfinfo "$F" | grep -E '^(Author|Creator|Producer|Title):' | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The script also needs a check of the PDF's XMP metadata. Run `pdfinfo -meta "$F"` if the PDF was built from a template that fills it.

## What the script cannot see

- Names in figures, screenshots, process models and event logs shown as examples.
- Whether the LNCS class was altered.
- Whether the abstract states the problem, goal, results and relation to other work.
- Whether the track chosen is right.

## Form checklist

- One track only.
- Title page with abstract and keywords, no names.
- Link to artifacts or datasets in a data availability or reproducibility subsection, or a statement of why not.
- Original, not under review elsewhere.
- LLM assistance disclosed if used.
- Student paper marked in EasyChair if it qualifies.
- An author able to register and present.

## Output

```text
[BPM submission] ready / blocked by <items>
[Track] <I/II/III> [Pages] <n>/16 including references and appendices
[LNCS unchanged] yes/no [Anonymity] text, metadata, figures, links: clean or <hits>
[Artifact link or reason] yes/no [Student paper marked] yes/no/n.a.
```

## Reverify each cycle

- The page limit, the metadata rule and the student-paper marking.
