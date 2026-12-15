---
name: ecir-submission
description: Use when auditing the final ECIR PDF and EasyChair entry: Springer LNCS template, page limit per track including appendices, anonymisation for double-blind tracks, ORCIDs, track selection and authorship freeze. Reports blockers. Does not edit the paper.
---

# ECIR submission

## The rule in one paragraph

Papers are in English, in Springer's LNCS template (LaTeX or Word), submitted through EasyChair with the right track selected. Full papers have 12 pages, short papers 6, replicability and resource papers 12, and IR-for-Good 6 to 12, plus additional pages for references. Appendices count toward the limit and go before the references. Papers over the limit are desk rejected. Double-blind tracks need a fully anonymous file, and once submitted, authorship cannot change. Resource papers are single-blind.

Call: https://www.ecir2027.co.uk/call-for-full-papers (read 2026-12-09; the 2027 cycle was already closed).

## Sweep

Set `A` to the strings that identify you, and `L` to the page limit of the track.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|github.com/yourname'; L=12
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(References|REFERENCES|Bibliography) *$' && r=$p
done
echo "pages $n; references heading on page ${r:-not found}"
[ -n "$r" ] && [ "$r" -gt $((L+1)) ] && echo "LOOK: body may run past $L pages"
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The heading test is a guide. Open the PDF and count the pages up to the references yourself, and check that any appendix sits before them.

## What the script cannot see

- Whether the template files or margins were changed.
- Whether the right track is selected in EasyChair.
- Names in figures, screenshots, code listings or the artifact repository.
- Whether an arXiv version is public, which the calls tell you to avoid timing near the deadline.
- For resource papers, nothing needs hiding, so skip the identity checks.

## Form checklist

- Track selected: full, short, replicability, resource or IR-for-Good.
- Abstract entered by the abstract deadline where the track has one, and a title and abstract that represent the paper.
- All authors listed before the deadline, because additions after it are grounds for desk rejection.
- Corresponding author named, matching the one who will sign the copyright form later.
- IR-for-Good: a theory of change section for new tools, methods, resources or interventions.
- Replicability: an anonymous repository link or an upload to EasyChair.
- ORCIDs in the paper, as Springer encourages.

## Output

```text
[ECIR submission] ready / blocked by <items>
[Track] <name> [Pages] body <n>/<limit>, appendix before references: yes/no
[Anonymity] text, metadata, figures, links: clean or <hits>, or single-blind (resource)
[Form] track, abstract, authors, corresponding author: done/not done
```

## Reverify each cycle

- Template link, page limits per track and the authorship rule.
