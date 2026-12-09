---
name: ecml-pkdd-submission
description: Use when auditing the final ECML PKDD PDF and CMT entry: 16 pages with references in LNCS, no margin tricks, blank author block, best-effort anonymity, separate appendix, conflicts and reviewer details. Reports blockers. Does not edit the paper.
---

# ECML PKDD submission

## The rule in one paragraph

Papers are in English, in LaTeX with the Springer LNCS kit, at most 16 pages including references. Over-length papers are rejected without review, and so are papers that cheat the limit with smaller margins, smaller fonts or negative vertical space. An appendix goes in a separate file; the paper itself must obey the 16 pages. Up to 10 MB of additional material can be uploaded. Review is double-blind and anonymisation is best-effort. Submissions go to CMT.

These are the 2026 rules (abstract 2026-03-05, paper 2026-03-12, 23:59 AoE). The 2027 call was not posted on 2026-12-09, so open it first.

Call: https://ecmlpkdd.org/2026/submissions-research-track/

## Sweep

Set `A` to strings that identify you.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|github.com/yourname'
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); echo "pages: $n (limit 16, references included)"
[ "$n" -gt 16 ] && echo "OVER: more than 16 pages"
pdfinfo "$F" | awk '/^Page size/{print}'
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper)|we previously (showed|proposed)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext -f 1 -l 1 -layout "$F" - | head -12
```

The last command prints the head of page 1 so you can see that the author block is blank.

## What the script cannot see

- Whether the LNCS class was altered. Search the preamble for `geometry`, `\vspace{-`, `\linespread`, `\setlength` and `\fontsize`.
- Whether margins match the kit. Compare the text block with a blank LNCS page.
- Names inside figures, screenshots and code listings.
- Whether links resolve without revealing you.

## Form checklist

- Author names and affiliations entered in CMT; the file's author block left blank, not filled with dummy names.
- Ethics questions answered.
- Email domains of conflicting institutions entered, and conflicting PC members and area chairs identified.
- A qualified reviewer from the authors nominated (the call asks for an author with a PhD).
- Generative AI use declared in the paper, in an appropriate section.
- Not under review elsewhere during the review period.
- Appendix and additional material uploaded as separate files.

## Output

```text
[ECML PKDD submission] ready / blocked by <items>
[Pages] <n>/16 including references [Class unmodified] yes/no
[Anonymity] text, metadata, figures, links: clean or <hits>
[Author block blank] yes/no [Appendix] separate: yes/no/none
[CMT] conflicts, ethics, reviewer nominee: done/not done
```

## Reverify each cycle

- Page limit, appendix handling and the template version.
- Conflict wording, reviewer duties and the AI declaration.
