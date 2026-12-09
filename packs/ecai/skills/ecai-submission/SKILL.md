---
name: ecai-submission
description: Use when auditing the final ECAI PDF and submission entry: 7 pages of body plus 2 for references and ethics, double-blind template, abstract and keywords, ORCIDs, quota, reciprocal reviewer and resubmission bundle. Reports blockers. Does not edit the paper.
---

# ECAI submission

## The rule in one paragraph

Papers are in English, in the ECAI 2027 LaTeX template with the double-blind option, uploaded as a self-contained PDF. They may have 7 pages of main text plus up to 2 more pages for references and an optional ethics statement. Style files, margins and fonts must not be changed. Overlength or materially misformatted papers may be rejected without review. Abstract and keywords are registered by 26 April 2027, the full paper is due 30 April 2027 (23:59 AoE), and the author list is final after the abstract deadline.

On 2026-12-09 the call said the template "will be published soon", so download it from the live site and do not reuse another year's.

Call: https://ecai2027.org/calls/main-track.html

## Sweep

Set `A` to the strings that identify you.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|github.com/yourname'
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(References|REFERENCES|Bibliography) *$' && r=$p
done
echo "pages $n; references heading on page ${r:-not found}"
[ "$n" -gt 9 ] && echo "OVER: more than 9 pages in total"
[ -n "$r" ] && [ "$r" -gt 8 ] && echo "LOOK: body may run past 7 pages"
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The heading test is a guide; open the PDF and count the body pages yourself.

## What the script cannot see

- Whether style files, margins or fonts were altered. Search the preamble for `geometry`, `\vspace{-`, `\linespread` and `\small` around body text.
- Whether the double-blind option is on in the template.
- Names in figures, screenshots and code listings.
- Whether an external link adds submission material, which the call does not allow.

## Form checklist

- Abstract of about 100 to 300 words in plain text and keywords entered; no placeholder.
- All authors entered by the abstract deadline, with ORCID and profile information.
- Within the quota: at most 5 papers as co-author and 3 as lead author.
- A reciprocal reviewer nominated from the authors who meets the three-paper rule, if one exists.
- Supplementary under 50 MB, anonymised.
- Resubmission bundle attached if the paper was rejected elsewhere in the last 12 months.
- Not under review at another archival venue until the final notification.

## Output

```text
[ECAI submission] ready / blocked by <items>
[Pages] body <n>/7, references and ethics <n>/2, total <n>/9
[Template] double-blind on, files unchanged: yes/no
[Anonymity] text, metadata, figures, links: clean or <hits>
[Form] abstract, authors, ORCIDs, quota, reciprocal reviewer: done/not done
```

## Reverify each cycle

- Template, page limits, quota numbers and the reciprocal reviewer rule.
