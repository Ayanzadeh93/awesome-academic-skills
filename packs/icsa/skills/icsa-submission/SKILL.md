---
name: icsa-submission
description: Use when auditing the final ICSA PDF and EasyChair entry: IEEE format, 10 pages including appendices plus 2 for references, double-anonymous text, AI-text guidelines, the anonymised artifact draft and the frozen author list. Reports blockers. Does not edit the paper.
---

# ICSA submission

## The rule in one paragraph

Submit through EasyChair. The paper may have at most 10 pages of main text including figures, tables and appendices, plus 2 pages that contain only references, in IEEE format. Technical research papers are double-anonymous, and non-compliance is desk-rejected without review. The call says authors must follow the IEEE Guidelines for AI-Generated Text, that the author list may not change after submission, and that an anti-plagiarism tool is used. The 2027 dates were abstract 30 October 2026 and paper updates until 4 November 2026.

Call: https://conf.researchr.org/track/icsa-2027/icsa-2027-papers (read 2026-12-10).

## Sweep

Set `A` to the strings that identify you or your system.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|SystemName|github.com/yourname'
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
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|study)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The heading test is a guide. Open the PDF and check that the last pages hold only references.

## What the script cannot see

- Whether the IEEE template was altered.
- Names in figures, screenshots, diagrams and code listings.
- Whether the anonymised artifact draft is truly anonymous.
- Whether the paper follows the IEEE Guidelines for AI-Generated Text, which you must read yourself.

## Form checklist

- Plagiarism: not published elsewhere and not under review elsewhere.
- Author list final, since no changes are allowed after submission.
- Anonymised artifact draft linked, or its absence explained in the paper.
- Track chairs may not submit to their own track.
- At least one author able to register and present in person.

## Output

```text
[ICSA submission] ready / blocked by <items>
[Pages] body <n>/10 incl. appendices, references <n>/2
[Template] IEEE, unchanged: yes/no
[Anonymity] text, metadata, figures, artifact draft: clean or <hits>
[Author list final and AI guidelines read] yes/no
```

## Reverify each cycle

- Page limit, anonymity rule and the abstract and paper dates.
