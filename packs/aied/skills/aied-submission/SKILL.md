---
name: aied-submission
description: Use when auditing the final AIED PDF and submission entry: Springer format, 14 or 8 pages including references, no appendix, double-masked text, area of interest chosen. Reports blockers. Does not edit the paper.
---

# AIED submission

## The rule in one paragraph

Papers use Springer's proceedings template (LaTeX or Word). A full paper is 14 pages including references, a short paper 8 pages including references, and appendices are not accepted. Papers that do not follow the required format may be rejected without review. Review is double-masked, so the file must carry no identifying information. The submission must say which area of interest it mainly belongs to. Abstracts are due 22 January 2027 and papers 1 February 2027, 11:59 pm AoE.

On 2026-12-09 the call said "a link to the submission management system will be posted here shortly", so check the live page for the portal.

Call: https://aied-conference.com/2027/call-for-papers/main-track

## Sweep

Set `A` to the strings that identify you or your system, and `L` to 14 for a full paper or 8 for a short paper.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|TutorX|github.com/yourname'; L=14
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}')
echo "pages $n (limit $L, references included)"
[ "$n" -gt "$L" ] && echo "OVER: more than $L pages"
pdftotext "$F" - | grep -niE '^ *(appendix|appendices)\b' && echo "LOOK: an appendix heading; appendices are not accepted"
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|system)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

Page count includes references. Open the PDF and confirm by eye.

## What the script cannot see

- Whether the Springer template was altered.
- Names or logos in screenshots of the system, classroom photos and figures.
- Whether a system or approach name that you coined appears anywhere.
- Whether a linked repository or pre-registration is truly anonymous.
- Whether the ethics content is adequate. That needs a reader.

## Form checklist

- Primary area of interest chosen: technical, human or societal.
- Paper type chosen: full, short or integrative review.
- Abstract in by 22 January 2027, and the paper by 1 February 2027.
- Contact details for the corresponding author, kept off the PDF.
- Any repository or pre-registration link anonymised, and listed as optional for reviewers.
- ORCIDs are added later, at camera-ready.

## Output

```text
[AIED submission] ready / blocked by <items>
[Pages incl. references] <n>/<14 or 8> [Appendix] none
[Anonymity] text, metadata, figures, system names, links: clean or <hits>
[Form] area, type, abstract, paper: done/not done
```

## Reverify each cycle

- The portal, template, page limits and whether appendices are allowed.
