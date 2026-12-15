---
name: seams-submission
description: Use when auditing the final SEAMS PDF and HotCRP entry: IEEEtran conference format, page limit for the paper type, lightweight double-anonymous text, a preprint with a different title, GenAI disclosure, ACM human-participants declaration and ORCIDs. Reports blockers. Does not edit the paper.
---

# SEAMS submission

## The rule in one paragraph

Submit through HotCRP at seams27.hotcrp.com. Use the IEEE conference format, `\documentclass[10pt,conference]{IEEEtran}` without the compsoc option. A full paper has 10 pages plus 2 for references, a short paper 6 plus 1, an industry paper 4 plus 1. Review is lightweight double-anonymous with at least three PC reviewers. The 2027 paper deadline was 23 October 2026. Communication goes through the PC chairs only.

Call: https://conf.researchr.org/track/seams-2027/seams-2027-research-track (read 2026-12-10).

## Sweep

Set `A` to the strings that identify you or your system, and `L` to the body page limit for your paper type.

```bash
F=paper.pdf; L=10; A='Surname1|Surname2|University of X|SystemName|github.com/yourname'
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(REFERENCES|References|Bibliography) *$' && r=$p
done
echo "pages $n; references heading on page ${r:-not found}"
[ "$n" -gt $((L+2)) ] && echo "OVER: more than $((L+2)) pages in total"
[ -n "$r" ] && [ "$r" -gt $((L+1)) ] && echo "LOOK: body may run past $L pages"
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|study)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

For a short paper use `L=6`, and for an industry paper `L=4`. The total allows one more page for references than that for a short or industry paper, so the `L+2` test is generous for those: check them by eye. The heading test is a guide, so open the PDF.

## What the script cannot see

- Whether the template is IEEEtran with the conference option and no compsoc option.
- Names in figures, screenshots and code listings.
- Whether additional online material is anonymous.
- Whether every reference exists, since fabricated references lead to desk rejection.

## Form checklist

- Different title on any preprint, which must not say it was submitted to SEAMS 2027.
- ORCIDs for authors.
- The ACM human-participants policy declaration, if people took part.
- GenAI use disclosed, except grammar-style editing.
- Not under review elsewhere, and aware that the chairs may share submission lists.

## Output

```text
[SEAMS submission] ready / blocked by <items>
[Type and pages] <type>, body <n>/<limit>, references <n>/<limit>
[Template] IEEEtran conference, no compsoc: yes/no
[Anonymity] text, metadata, figures, online material: clean or <hits>
[ORCIDs, declaration, GenAI, references] done/not done
```

## Reverify each cycle

- Template, page limits by type and the anonymity rule.
