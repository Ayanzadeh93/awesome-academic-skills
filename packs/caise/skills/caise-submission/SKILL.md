---
name: caise-submission
description: Use when auditing the final CAiSE 2027 PDF and EasyChair entry: the new LNCS template, 14 pages excluding references, double-blind text, the paper type, keywords, the artifact statement and the AI usage statement. Reports blockers. Does not edit the paper.
---

# CAiSE submission

## The rule in one paragraph

Submit a PDF in Springer's LNCS format, using the new template released on 3 September 2026, through EasyChair. The paper has at most 14 pages excluding references and including all text, figures and appendices. Review is double-blind. Papers that violate the anonymity rules are desk rejected, and so are papers that do not conform to the format, are over the page limit or are obviously out of scope. The abstract is due on 4 November 2026 and is mandatory and firm, with the paper on 15 November. Read on 2026-12-14 from https://caise2027seville.org/calls/papers/.

## Sweep

Set `A` to strings that identify you, your tool or your institution.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|ToolName|github.com/yourname'; LIMIT=14
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(References|REFERENCES|Bibliography) *$' && r=$p
done
echo "pages $n; references heading on page ${r:-not found}"
[ -n "$r" ] && [ "$r" -gt "$((LIMIT+1))" ] && echo "LOOK: body may run past $LIMIT pages before the references"
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|tool|study)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdftotext "$F" - | grep -noE 'https?://[^ )]+' | grep -viE 'anonymous' && echo "LOOK: link that may identify"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The heading test is a guide. Open the PDF and check that figures and any appendices fall inside the 14 pages, and that only references follow.

## What the script cannot see

- Whether the new LNCS template was used, or an older class altered.
- Names in figures, screenshots, photos and model listings.
- Whether the abstract identifies the problem, impact and method and the position in IS Engineering.
- Whether the artifact statement and AI usage statement are present.

## Form checklist

- Type chosen in the system: technical, empirical or exploratory.
- Three to five keywords at the end of the abstract.
- Not published and not under review elsewhere. Non-archival preprints are allowed.
- Artifact Availability and Reproducibility Statement provided, with anonymised links.
- AI usage statement included.
- Author list final, since changes after acceptance need approval of the Program Chairs and all involved authors.

## Output

```text
[CAiSE submission] ready / blocked by <items>
[Pages] <n> body incl. figures and appendices /14 [New LNCS template] yes/no
[Anonymity] text, metadata, figures, links: clean or <hits>
[Type, keywords, artifact statement, AI statement] yes/no
```

## Reverify each cycle

- The template version, page limit and the abstract deadline.
