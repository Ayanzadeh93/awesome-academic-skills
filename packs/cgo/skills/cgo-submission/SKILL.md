---
name: cgo-submission
description: Use when auditing the final CGO PDF and HotCRP entry: ACM SIGPLAN review and anonymous options, 11 pages excluding bibliography, line and page numbers, letter size, black-and-white readability, the Tool or Practical title prefix, ORCIDs and declared conflicts. Reports blockers. Does not edit the paper.
---

# CGO submission

## The rule in one paragraph

Submit a PDF through HotCRP at https://cgo27.hotcrp.com/. The paper has at most 11 pages of text excluding the bibliography, in ACM SIGPLAN format on letter-size paper, double-blind, with page numbers and line numbers. Papers that do not follow the guidelines may be outright rejected at the program chairs' discretion. Every author needs an ORCID. All conflicts must be declared. Tool papers carry the title prefix `Tool:` and practical experience papers `Practical:`. Appendices go to the supplementary file, not the main PDF. Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

## Sweep

Set `A` to strings that identify you or your system.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|SystemName|github.com/yourname'; LIMIT=11
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *[0-9]* *(References|REFERENCES|Bibliography) *$' && r=$p
done
echo "pages $n; references heading on page ${r:-not found}"
[ -n "$r" ] && [ "$r" -gt "$((LIMIT+1))" ] && echo "LOOK: body may run past $LIMIT pages before the references"
pdfinfo "$F" | awk '/^Page size/{print}'
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|tool|compiler)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext -f 1 -l 1 "$F" - | head -15
```

Check that the page size is letter (612 x 792 pts), that line numbers appear in the margin and that page numbers are present. The script cannot see those.

## What the script cannot see

- Whether `review` and `anonymous` options are on and the SIGPLAN style is unchanged.
- Whether plots are readable in black and white.
- Whether the title prefix is right.
- Names in figures and source file names inside the PDF.

## Form checklist

- Original, not published and not under review. A workshop paper without copyrighted proceedings is acceptable.
- Authors and affiliations, topics and conflicts entered in HotCRP. Adding or removing authors after the deadline needs the program chair's approval.
- ORCIDs obtained.
- Conflicts registered by the call's rules: advisors and advisees forever, family, collaborators and shared institutions within five years, and others you think matter.
- Interest in submitting an artifact stated.
- Supplementary material uploaded at submission and anonymised.

## Output

```text
[CGO submission] ready / blocked by <items>
[Type and prefix] <type> [Pages] body <n>/11, bibliography unlimited
[acmart options] sigplan,screen,review,anonymous: yes/no [Letter size, page and line numbers] yes/no
[Anonymity] text, metadata, figures, supplement: clean or <hits> [Conflicts declared, ORCIDs] yes/no
```

## Reverify each cycle

- The page limit, the template options and the conflict rules.
