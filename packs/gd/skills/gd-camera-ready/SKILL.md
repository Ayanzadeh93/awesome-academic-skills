---
name: gd-camera-ready
description: Use when preparing the GD camera-ready due 29 July in the 2026 cycle for papers and posters: open-access LIPIcs, extra space after acceptance, authors restored, declarations kept and an on-site presenter. The call states no final page limit. Does not edit the paper.
---

# GD camera-ready

## What the 2026 call states

- Camera-ready for papers and posters is due 29 July 2026 (AoE).
- Proceedings are in the open-access LIPIcs series, and submissions follow the LIPIcs author instructions.
- "Accepted papers will have additional space to facilitate incorporating reviewer comments."
- Regular papers are presented on site by one of the authors. A limited number of remote presentations, at most four, was allowed for requests made at submission. An author of each remote presentation must register.
- A paper that is not presented, other than a remote one, "can be excluded from publication in the proceedings".
- Selected papers are invited to a JGAA special issue, and two Track 2 papers to TVCG.

Read on 2026-12-15 from https://graphdrawing.github.io/gd2026/pages/cfp. The call states no final page limit or number of lines for the camera-ready. Use the acceptance email and the LIPIcs instructions.

## Checklist

1. Apply reviewer comments, using the extra space.
2. Restore authors and affiliations following the LIPIcs instructions. The submission was anonymous, and the class file handles the front matter, so confirm how.
3. Keep the `\category` and the declarations (`\GAIDecl`, `\USEDecl`) where they apply.
4. Check that no "et al." remains if you follow the call's citation guidance.
5. Verify every reference.
6. Plan one presenter. Register that author.
7. For a poster, submit the final abstract and prepare the poster.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext "$F" - | grep -n 'et al' && echo "LOOK: et al. in the text"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Reviewer comments applied] yes/no [Authors restored] yes/no [Declarations kept] yes/no/n.a.
[Presenter registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date, the space allowance and the presentation rule.
