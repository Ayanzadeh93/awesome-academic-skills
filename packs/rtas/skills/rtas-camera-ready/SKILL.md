---
name: rtas-camera-ready
description: Use when preparing the RTAS camera-ready due 30 March 2027: up to 12 pages of technical content, acknowledgments and references beyond, ORCID iDs, AI disclosure, IEEE Xplore proceedings and an in-person presenter. Does not state a source or copyright procedure.
---

# RTAS camera-ready

## What the 2027 pages state

- Camera-ready is due Tuesday 30 March 2027.
- "Accepted papers may use up to 12 pages of technical content to address reviewer feedback. Additional pages remain restricted to acknowledgments and references only."
- Every author needs an ORCID iD.
- Generative-AI use must be disclosed in the Acknowledgments in line with IEEE publication policies.
- "At least one author of each accepted paper must present the paper in person at RTAS 2027. Papers that are not presented will be removed from the IEEE Xplore digital library proceedings. Pre-recorded video presentations are not permitted."

Read on 2026-12-15 from https://2027.rtas.org/submission/ and https://2027.rtas.org/cfp/. The pages describe no copyright form, no source-upload step and no author-list rules. Use the acceptance email.

## Checklist

1. Apply reviewer points, within 12 pages of technical content. The rebuttal could not promise changes, so apply what the reviews require.
2. Restore authors and affiliations as the acceptance instructions say.
3. Confirm an ORCID iD for every author.
4. Keep or update the AI disclosure in the Acknowledgments.
5. Verify every reference.
6. Decide on the optional artifact evaluation, whose submission deadline is 18 February, before camera-ready.
7. Register at least one author to present in person.

## Sweep

```bash
F=final.pdf; LIMIT=12
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qiE '^ *(acknowledg[a-z]*|references|bibliography) *$' && r=$p
done
echo "pages $n; acknowledgments or references heading on page ${r:-not found}"
[ -n "$r" ] && [ "$r" -gt "$((LIMIT+1))" ] && echo "LOOK: technical content may run past $LIMIT pages"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

Open the PDF to confirm that technical content ends by page 12.

## Output

```text
[Reviewer points applied] yes/no [Technical pages] <n>/12 [ORCID for all authors] yes/no
[AI disclosure kept] yes/no/n.a. [In-person presenter registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date, the 12-page rule and the presentation requirement.
