---
name: rtas-submission
description: Use when auditing the final RTAS PDF: IEEEtran 10pt conference, 11 pages of technical content with only acknowledgments and references beyond, double-anonymous, AI disclosure in the Acknowledgments, ORCID for each author and the firm deadline. Reports blockers. Does not edit the paper.
---

# RTAS submission

## The rule in one paragraph

Submit through the RTAS HotCRP site by 5 November 2026, 11:59 PM AoE. The deadline is firm. Use the IEEE conference template with 10pt font, default margins and default line spacing, with `\documentclass[10pt, conference]{IEEEtran}`. The main body is "strictly limited to 11 pages of technical content", and extra pages are only for acknowledgments and references. The chairs "reserve the right to desk-reject" for violations of format, page limits, double-anonymous requirements or the generative AI policy, and may ask for paper sources. Every author needs an ORCID iD. Read on 2026-12-15 from https://2027.rtas.org/submission/ and https://2027.rtas.org/cfp/.

## Sweep

```bash
F=paper.pdf; LIMIT=11; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qiE '^ *(acknowledg[a-z]*|references|bibliography) *$' && r=$p
done
echo "pages $n; acknowledgments or references heading on page ${r:-not found}"
[ -n "$r" ] && [ "$r" -gt "$((LIMIT+1))" ] && echo "LOOK: technical content may run past $LIMIT pages"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The heading test is a guide. Open the PDF and confirm that technical content ends by page 11 and that only acknowledgments and references follow. A heading may be missing, or reference text may sit on page 11 with content.

## What the script cannot see

- Whether the template was changed, such as font size, margins or line spacing.
- Whether the paper meets the TCRTS Double-Anonymous Submission Requirements, which the call links to.
- Whether the timing properties are stated and the track requirement is met.
- Whether the AI disclosure and the workshop-paper disclosure are present.

## Form checklist

- Original, not previously published or concurrently submitted. A workshop version with a DOI needs at least 30 percent new material and a disclosure in the form.
- Track chosen, and its requirement met: real implementation or case study for Track 1, real-system use case and experiments for Track 2.
- ORCID iD entered for each author.
- Supplement, if any, uploaded as a PDF or ZIP of at most 600 MB, with no public links in the paper.
- Generative-AI use disclosed in the Acknowledgments, naming the sections or artifacts assisted.

## Output

```text
[RTAS submission] ready / blocked by <items>
[Body pages] <n>/11 [Template unchanged] yes/no [Identity strings found] none/<list>
[ORCID for all authors] yes/no [AI disclosure] yes/no/n.a. [Workshop version disclosed] yes/no/n.a.
```

## Reverify each cycle

- The template line, the page limit, the desk-reject list and the deadline.
