---
name: issre-submission
description: Use when auditing the final ISSRE PDF: category page limits including references, the EasyChair upload, one date for abstract and paper, and the fact that the template and anonymity rule were not readable. Reports blockers. Does not edit.
---

# ISSRE submission

## The rule in one paragraph

Submit through EasyChair (link on the call). Choose the category and keep to its length including references: 12 pages for RES and PER, 6 to 10 for TAR; Industry short papers are 4 pages and full papers 6; Fast Abstracts and Project Highlights 2. Abstract and paper share a deadline of 24 April 2026 (AoE). The proceedings are published by IEEE Computer Society Conference Publishing Services and submitted to IEEE Xplore. The call text read does not state the template, the anonymity rule or the review model, and the guideline pages it links were unreadable, so confirm them in the live submission instructions. Read on 2026-12-15 from https://easychair.org/cfp/ISSRE2026.

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (RES/PER 12, TAR 6-10, all including references)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):' && echo "LOOK: if the live rules require anonymity, Author must be empty"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- The template and anonymity requirement.
- The category fit.
- Whether data and tool links are acceptable for review.

## Output

```text
[ISSRE submission] ready / blocked by <items>
[Category] RES/PER/TAR [Pages incl. refs] <n> [Template and anonymity confirmed on live page] yes/no [Abstract registered] yes/no
```

## Reverify each cycle

- The lengths, the template and the anonymity rule.
