---
name: sdm-submission
description: Use when auditing the final SDM PDF: eight pages including text and figures, U.S. Letter, SIAM double-column macro, triple-blind anonymization with rejection without review for violations, and the LLM disclosure in the form. Reports blockers. Does not edit.
---

# SDM submission

## The rule in one paragraph

Submit through OpenReview (the SDM26 group on openreview.net, linked from the call). Papers have a maximum length of eight pages including all text and figures, on U.S. Letter, in LaTeX2e with SIAM's double-column macro; "papers prepared using other macros will not be accepted". References and appendices are unlimited and may not be reviewed. "Review will be triple blind: submissions must be anonymized. Violations of the blind policy will result in rejection without review." Having a paper on arXiv is allowed. The abstract is due before the paper and is required. LLM use must be disclosed in the submission form. Read on 2026-12-15 from the SDM'26 call for contributions as posted by the SIAM SDM publicity chairs on 30 March 2026 to the IFI-CI-Event mailing list (https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html). The official siam.org call page could not be read from this environment, so this is a copy of the call, not the page itself. The next edition's call wins.

## Sweep

```bash
F=paper.pdf
ID='Surname|University|Lab|ProjectName'   # your names, affiliations, grants, project names
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (8 for text and figures; references and appendices follow)"
pdfinfo "$F" | awk '/^Page size/{print; if (($3+0)<611||($3+0)>613||($5+0)<791||($5+0)>793) print "LOOK: not U.S. Letter (612 x 792 pts)"}'
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):' && echo "LOOK: Author must be empty"
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'acknowledg|funded by|grant no|github.com/|under review' && echo "LOOK: acknowledgment, repository link or status wording"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- The SIAM macro, and whether body text stops on page 8.
- Identity in figures, file names or links.
- The LLM disclosure in the form.

## Output

```text
[SDM submission] ready / blocked by <items>
[Pages of text+figures] <n> of 8 [US Letter] yes/no [SIAM macro] yes/no [Anonymized] yes/no [LLM disclosure in form] yes/no/n.a. [Abstract registered] yes/no
```

## Reverify each cycle

- The page rule, the blind policy and the OpenReview group.
