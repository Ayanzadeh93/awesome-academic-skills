---
name: alenex-camera-ready
description: Use when preparing an accepted ALENEX paper: the same double-column macro, title and abstract folded into the body, 12 pages including them then unlimited references, a public full version for material that does not fit, and the artifact evaluation option. Reports blockers. Does not edit.
---

# ALENEX camera-ready

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ALENEX26 (2026 edition; camera-ready was 15 October 2025).

- Use "the same double column formatting macro as the submissions".
- "The title and abstract should be incorporated into the main body of the paper. Title, abstract, and body of the paper altogether must not exceed 12 pages, followed by unlimited references."
- If supporting material does not fit, "the full version of the paper containing this information must be referenced in the conference version and made available at a public repository, such as arXiv, by the time the final version is submitted".
- Authors are encouraged to make software and data public with proper references.
- The PC may invite the authors of the 2 to 3 best accepted papers to submit longer versions to Algorithmica.
- Proceedings are posted online in mid-January.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (title, abstract and body at most 12, then references)"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Checklist

1. Reviewer points applied.
2. Final-version instructions from the acceptance notice followed.
3. Full version posted if material was cut.
4. Public repository linked.
5. Artifact evaluation decision made (voluntary).

## Output

```text
[ALENEX camera-ready] ready / blocked by <items>
[Pages title+abstract+body] <n> [Full version public] yes/no/n.a. [Fonts embedded] yes/no [Sweep clean] yes/no
```

## Reverify each cycle

- The instructions that SIAM and the chairs send after notification.
