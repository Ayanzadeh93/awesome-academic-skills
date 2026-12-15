---
name: tacas-submission
description: Use when auditing the final PDF and EasyChair entry for a TACAS 2027 paper: LNCS format, 18 or 6 pages excluding the bibliography, the data availability statement, double-blind rules for research papers, conflicts of interest and the five-paper cap. Reports blockers. Does not edit the paper.
---

# TACAS submission

## The rule in one paragraph

Submit a pdf through the EasyChair author interface by 15 October 2026 (AoE, firm). Use Springer's LNCS class (`llncs.cls`). Regular research, case-study and regular tool papers have at most 18 pages and tool demonstration papers at most 6, each with an optional appendix, all excluding the bibliography. Each author can submit at most 5 papers. A data availability statement before the references is mandatory. Double-blind review applies, for TACAS, only to regular research papers. Submissions that do not follow the format and length may be rejected immediately. Read on 2026-12-14 from https://www.etaps.org/2027/cfp.

## Sweep

Set `A` to strings that identify you or your tool. Use `N` as the page limit of the body plus bibliography in your own count. The script finds where the bibliography starts and where the data availability statement sits.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|ToolName|github.com/yourname'; LIMIT=18; BLIND=yes
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""; d=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(References|REFERENCES|Bibliography) *$' && r=$p
  [ -z "$d" ] && echo "$t" | grep -qiE 'data availability' && d=$p
done
echo "pages $n; bibliography starts on page ${r:-not found}; data availability on page ${d:-not found}"
[ -z "$d" ] && echo "MISSING: data availability statement"
[ -n "$r" ] && [ "$r" -gt "$((LIMIT+1))" ] && echo "LOOK: body may run past $LIMIT pages before the bibliography"
if [ "$BLIND" = yes ]; then
  pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
  pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|tool)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
  pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
fi
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

Open the PDF and confirm where the bibliography starts and that the optional appendix follows it or the body as the class file arranges. The script cannot tell appendix from bibliography.

## What the script cannot see

- Whether `llncs.cls` was altered, such as margins or fonts.
- Names in figures, screenshots and tool output.
- Whether an optional appendix is appropriate.
- A conflict of interest you forgot to declare.

## Form checklist

- Conflicts of interest declared, using the call's six sources. Falsely declared conflicts risk rejection without consideration of merit.
- At most 5 submissions for each author.
- Original, unpublished, not submitted elsewhere, and not sent to several ETAPS conferences.
- For a research paper, authors, affiliations and identifying acknowledgments omitted, prior work in the third person.
- For a tool or demo paper, the artifact plan for 29 October.
- One author able to attend in person.

## Output

```text
[TACAS submission] ready / blocked by <items>
[Category] <type> [Pages] body <n>/<limit>, appendix <n>
[LNCS unchanged] yes/no [Data availability statement] yes/no
[Anonymity, research papers only] clean / <hits> / n.a.
[Conflicts declared] yes/no [Papers per author <= 5] yes/no
```

## Reverify each cycle

- Page limits, the data availability rule and the double-blind scope.
