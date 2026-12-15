---
name: sat-camera-ready
description: Use when preparing the SAT camera-ready: LIPIcs proceedings under CC-BY with authors retaining rights, the 14 May 2026 deadline as a template, the AI rule and presenter registration. Does not state a camera-ready page limit, which the call does not give.
---

# SAT camera-ready

## What the 2026 call states

- Camera-ready version due 14 May 2026 (AoE).
- Accepted papers appear in the Leibniz International Proceedings in Informatics (LIPIcs), a free open electronic archive. Authors retain full rights, and papers are published under a CC-BY licence.
- One author of each accepted paper is expected to present it.
- The long or short classification affects the length of the presentation.
- The AAAI-based AI policy applies: no AI-generated text outside the experimental setup, editing or polishing allowed, and AI systems cannot be authors or citable sources.

Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp. The call text gives no page limit for the camera-ready, so use the instructions that accompany the acceptance and the LIPIcs author instructions.

## Checklist

1. Address reviewer comments you can, in the body and not only the appendix.
2. Switch the LIPIcs options from the submission version to the final ones as the author instructions say.
3. Fill in the metadata: authors, affiliations, ORCID if asked, ACM classification and keywords, funding and acknowledgments.
4. Add the artifact link for a tool paper, with a persistent identifier if possible.
5. Check every reference. Do not leave generated references that you have not verified.
6. Run the sweep below.
7. Register an author who will present, with full registration.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdfinfo "$F" | grep -E '^(Title|Author):'
```

## Licence

CC-BY means anyone may reuse the paper with attribution. Check that the figures and code listings in it are yours to license that way.

## Output

```text
[Final PDF built with LIPIcs final options] yes/no [Metadata complete] yes/no
[Artifact link added] yes/no/n.a. [References verified] yes/no
[Presenter registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date, licence and presenter rule.
