---
name: icst-submission
description: Use when auditing the final ICST PDF and HotCRP entry: IEEE two-column letter template, 10 pages including appendices plus 2 for references, double-blind text and artifacts, AI disclosure and the replication package. Reports blockers. Does not edit the paper.
---

# ICST submission

## The rule in one paragraph

Submit through HotCRP, in the two-column IEEE conference format (letter-format template, conference option). The paper may be 10 pages including all text, figures, tables and appendices, with two further pages containing only references. Only full papers are accepted to the research track. Review is double-blind with at least three programme committee members, and a submission that does not comply with the anonymity rules may be rejected without further review. The paper deadline for the 2027 cycle was 2 November 2026.

Call: https://conf.researchr.org/track/icst-2027/icst-2027-research-papers (read 2026-12-10).

## Sweep

Set `A` to the strings that identify you or your tool.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|ToolName|github.com/yourname'
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(REFERENCES|References|Bibliography) *$' && r=$p
done
echo "pages $n; references heading on page ${r:-not found}"
[ "$n" -gt 12 ] && echo "OVER: more than 12 pages in total"
[ -n "$r" ] && [ "$r" -gt 11 ] && echo "LOOK: body may run past 10 pages"
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|tool)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The heading test is a guide. Open the PDF and check that pages 11 and 12 hold only references. An acknowledgement section is a hit here, but an anonymised AI-disclosure statement is expected where AI was used, so read the hit before deleting it.

## What the script cannot see

- Whether the IEEE template options were changed, which the call treats as a format violation.
- Names in figures, screenshots, tool logos and code listings.
- Whether the replication package is truly anonymous.
- Whether every reference exists. Check them yourself, because submissions undergo reference screening.

## Form checklist

- Plagiarism: not published elsewhere and not under review elsewhere.
- Authorship follows the IEEE policy on authorship.
- Replication package link anonymised, or its absence explained in the paper.
- AI-generated content disclosed in an anonymised acknowledgments statement, if any was used.
- No public preprint that says it was submitted to ICST 2027.
- At least one author able to register and present in person.

## Output

```text
[ICST submission] ready / blocked by <items>
[Pages] body <n>/10 incl. appendices, references <n>/2
[Template] IEEE letter, conference option, unchanged: yes/no
[Anonymity] text, metadata, figures, package: clean or <hits>
[AI disclosure and reference check] done/not done
```

## Reverify each cycle

- Template options, page limit and the double-blind wording.
