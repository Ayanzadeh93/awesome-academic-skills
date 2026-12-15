---
name: er-submission
description: Use when auditing the final ER PDF: Springer LNCS style, 16 pages for a full paper or 10 for a short paper including references, double-blind anonymity with anonymized repositories, and the EasyChair submission. Reports blockers. Does not edit the paper.
---

# ER submission

## The rule in one paragraph

Submit through EasyChair at https://easychair.org/conferences/?conf=er2026. The 2026 abstract was mandatory and was due 12 May (after extension from 5 May), with the paper due 19 May (extended from 12 May), 23:59 AoE. Choose the paper type at submission: full papers are 16 pages including references and short papers are 10 pages including references, both in the Springer LNCS style. The review is double-blind: remove self-references, acknowledgments and project names, and anonymize repositories and online supplementary material. Manuscripts "not properly anonymized or not aligned with the LNCS style or exceeding the page limit will be desk-rejected". Submissions not primarily about conceptual modeling "shall be rejected without undergoing formal review". Read on 2026-12-15 from https://er2026.org/cfp.html and https://er2026.org/dates.html. The cycle is closed, so these are the 2026 rules.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example|ProjectName'   # replace with your own names, affiliations, domains and project names
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (limit 16 full, 10 short, references included)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Page size):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -niE 'acknowledg|funded by|grant' && echo "LOOK: funding or acknowledgments text"
pdftotext "$F" - | grep -niE 'github\.com/|gitlab\.com/|osf\.io/' && echo "LOOK: repository link, confirm it is anonymized"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

An empty `Author:` line is what you want.

## What the script cannot see

- Whether the LNCS style is unmodified.
- Whether the topic is primarily conceptual modeling.
- Whether the repository links go through an anonymization service.
- Whether "our previous work" phrasing is left.

## Form checklist

- Paper type chosen to match the page count.
- Abstract registered by the abstract deadline.
- Paper not under evaluation, published or accepted in a journal or another conference.
- The call states no AI-use policy, so follow the LNCS and Springer rules in the camera-ready.

## Output

```text
[ER submission] ready / blocked by <items>
[Type and pages with references] <full or short> <n>/<16 or 10> [LNCS style] yes/no [Identity strings] none/<list>
[Repositories anonymized] yes/no/n.a. [Conceptual modeling is the focus] yes/no
```

## Reverify each cycle

- The page limits, the desk-rejection sentence and the anonymization paragraph.
