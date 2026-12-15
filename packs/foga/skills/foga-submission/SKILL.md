---
name: foga-submission
description: Use when auditing the final FOGA PDF: ACM sigconf two-column format, 12 pages including references, no names or affiliations, neutral prior-work citations and the separate Linklings account. Reports blockers. Does not edit.
---

# FOGA submission

## The rule in one paragraph

Submit through Linklings (a separate account from GECCO). The paper uses the ACM two-column sigconf style, is a PDF of at most 12 pages including references, and "over-length papers will be rejected without review". Review is double-blind: omit names and affiliations, make sure identity is "not easily revealed" and refer to prior work neutrally. Authors accept the ACM Publications Policies, including the policy on research involving human participants, and must obtain ORCID IDs. Read on 2026-12-15 from https://naco.liacs.nl/foga2025/submission (2025 edition). The live call wins.

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
P=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); echo "pages $P (limit 12 including references)"
[ "$P" -gt 12 ] && echo "STOP-LOOK: over 12 pages, rejected without review"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Producer):' && echo "LOOK: Author must be empty and metadata must not name you"
pdftotext -l 2 "$F" - | grep -nE '@[A-Za-z0-9.-]+\.[a-z]{2,}' && echo "LOOK: e-mail address near the front"
pdftotext "$F" - | grep -nE '\b(we|our) (previous|earlier|prior) (work|paper)|in our (previous|earlier|prior)' && echo "LOOK: first-person self-reference"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdffonts "$F" | grep -i 'Type 3' && echo "LOOK: Type 3 fonts are not acceptable, see the camera-ready skill"
```

## What the script cannot see

- Whether the sigconf style was used.
- Identifying text inside figures.
- Whether supplementary files are anonymous.

## Output

```text
[FOGA submission] ready / blocked by <items>
[Pages incl. refs] <n> [sigconf] yes/no [Blind] yes/no [Fonts embedded, no Type 3] yes/no [ORCID for all authors] yes/no
```

## Reverify each cycle

- The format, blind and page-limit lines.
