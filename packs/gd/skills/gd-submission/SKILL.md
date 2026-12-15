---
name: gd-submission
description: Use when auditing the final GD PDF: gd-lipics-v3 class, the category macro for track and type, the line limit, an anonymous paper or a poster abstract with names, the AI and user-study declarations, and EasyChair. Reports blockers. Does not edit the paper.
---

# GD submission

## The rule in one paragraph

Submit through EasyChair a PDF prepared with the LIPIcs author instructions and the class file `gd-lipics-v3.cls`, which wraps the LIPIcs class and counts lines. Use `\category` to give the track and the contribution type, and `\GAIDecl` and `\USEDecl` for the generative-AI and user-study ethics declarations. Limits: 500 lines for long papers, 250 for short papers, 80 for poster abstracts and 100 for contest contributions. They exclude front matter, acknowledgements, references and appendices. Papers are lightweight double-blind, so names, affiliations and email addresses stay out. Poster submissions are single-blind, so the abstract carries them. A poster submission is two PDFs: the abstract and the poster. Read on 2026-12-15 from https://graphdrawing.github.io/gd2026/pages/cfp.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (the limit is in lines, read the class line numbers)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text (papers only)"
pdftotext "$F" - | grep -nE '[[:alnum:]._-]+@[[:alnum:]-]+\.[[:alpha:]]+' && echo "LOOK: email address in the text (papers only)"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

Skip the identity checks for a poster abstract, which should carry names. The line limit is counted by the class, not by the page count. Read the line numbers in the margin of the last body page.

## What the script cannot see

- Whether the body stays within 500 or 250 lines and whether unnumbered text hides lines.
- Whether the `\category` macro names the right track and type.
- Whether the appendix is clearly marked.
- Whether self-references are in the third person.
- Whether the declarations are present when they apply.

## Form checklist

- Track 1 or Track 2, and long or short, set with `\category`.
- Conflicts of interest with PC members declared in the form.
- A request for remote presentation made at submission, if one is needed.
- Original and not published or under review elsewhere, except for posters.
- Abstract submitted by 6 May and paper by 13 May in 2026, or poster and abstract by 8 July.

## Output

```text
[GD submission] ready / blocked by <items>
[Track] 1/2 [Type] long/short/poster [Lines] <n>/<limit> [Identity strings in paper] none/<list>
[Appendix marked] yes/no/n.a. [AI declaration] yes/no/n.a. [User-study declaration] yes/no/n.a.
```

## Reverify each cycle

- The class file version, the limits, the macros and the blind rules per type.
