---
name: itcs-camera-ready
description: Use when preparing an accepted ITCS paper: the LIPIcs electronic proceedings, the one-page abstract option on request to the PC chair, the full version posted online before the conference, the AI Disclosure and an in-person presenter. The page gives no camera-ready date or page limit. Does not state them.
---

# ITCS camera-ready

## What the 2027 page states

- "The accepted papers will be published by LIPIcs in the electronic proceedings of the conference."
- "Authors of accepted papers can ask the PC chair to have only a one page abstract of the paper appear in the proceedings, along with a URL pointing to the PDF of the full paper on an online archive."
- "It is generally expected that authors of accepted papers will make full versions of their papers, with proofs, available before the conference begins."
- Papers accepted to ITCS "should not be submitted to any other archival conferences".
- "All the talks will be in person: at least one author of each accepted paper is expected to register for the conference and give an in-person presentation." Authors are also asked to upload a 20 to 25 minute pre-recorded talk that will be posted online.
- Substantive generative-AI use is disclosed in an AI Disclosure statement at the end of the paper.

Read on 2026-12-15 from https://itcs-conf.org/. The page gives no camera-ready date, no final page limit and no copyright procedure. Use the acceptance email and the LIPIcs author instructions.

## Checklist

1. Apply reviewer points.
2. Restore authors and affiliations following the LIPIcs instructions. The submission had names in the metadata only, so confirm how the final front matter is built.
3. Keep the AI Disclosure if it applies.
4. Verify every reference.
5. Decide between the full paper and the one-page abstract with a URL, and tell the PC chair if you choose the abstract.
6. Post the full version, with proofs, on arXiv, ECCC or ePrint before the conference.
7. Register at least one author for the conference.
8. Record and upload the 20 to 25 minute talk when the organizers ask.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the limit in the acceptance email)"}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Reviewer points applied] yes/no [Authors restored per LIPIcs] yes/no [Proceedings form] full / one-page abstract + URL
[Full version posted] yes/no [Presenter registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready instructions, the page limit and the proceedings paragraph.
