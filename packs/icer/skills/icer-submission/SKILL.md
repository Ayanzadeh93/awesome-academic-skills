---
name: icer-submission
description: Use when auditing the final ICER PDF and HotCRP entry: single-column anonymous ACM template, 18 pages excluding references, appendices before references, anonymisation, ethics checkboxes and the structured abstract. Reports blockers. Does not edit the paper.
---

# ICER submission

## The rule in one paragraph

Submit through HotCRP, in the ACM single-column submission format (LaTeX `acmart` with `manuscript,review,anonymous`, or the single-column Word template). The paper may run to 18 pages excluding references, appendices count and sit before the references, and a second column means "you have done it wrong". Review is double-anonymous, and work that is not sufficiently anonymised is desk-rejected without an option to redact and resubmit. Final versions go through ACM TAPS, which wants your source files.

Call: https://icer2026.acm.org/track/icer-2026-papers (the 2026 call, read 2026-12-09; check for a 2027 page).

## Sweep

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|Course ?[0-9]+|IRB|grant'
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(References|REFERENCES|Bibliography) *$' && r=$p
done
echo "pages $n; references start on page ${r:-not found}"
[ -n "$r" ] && [ "$r" -gt 19 ] && echo "LOOK: body may run past 18 pages"
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdfinfo "$F" | grep -E '^(Author|Title|Creator): +[^ ]' && echo "LOOK: PDF metadata names a source or author"
pdftotext -f 1 -l 1 -layout "$F" - | head -25
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The page test is a guide. Open the PDF and confirm that page 19 and beyond hold only references.

## What the script cannot see

- Whether the layout is single column, which the call insists on.
- Names in figures, screenshots, course materials and positionality statements.
- Redactions done with black boxes. Text under them can still be read.
- Whether the title identifies a recognisable project.
- Whether the LaTeX class options include `anonymous`.

## Form checklist

- Title, abstract and authors in by the abstract deadline, and the abstract accurate.
- Checkbox: read the ACM policy on research involving human participants.
- Ethics approval option selected and details entered, hidden from reviewers.
- Checkbox: read the ACM policy on plagiarism, misrepresentation and falsification, with no version under submission elsewhere, and any overlap with your own earlier work disclosed to the chairs.
- Checkbox: read the ICER anonymisation policy.
- A structured abstract if the paper is empirical, which is recommended and not required.
- Accessibility pass done, as the call strongly recommends.

## Output

```text
[ICER submission] ready / blocked by <items>
[Pages excl. references] <n>/18 [Single column] yes/no [Appendix before refs] yes/no
[Anonymity] text, metadata, figures, links, redactions: clean or <hits>
[HotCRP] ethics, plagiarism, anonymisation checkboxes: done/not done
```

## Reverify each cycle

- Page limit, template options and the checkboxes in the live call.
