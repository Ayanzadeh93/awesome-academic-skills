---
name: ppsn-submission
description: Use when auditing the final PPSN PDF: Springer LNCS, 14 pages excluding references, single-blind so names stay, a clean reference list, a cited supplement and awareness of the Springer AI Authorship Policy. Reports blockers. Does not edit the paper.
---

# PPSN submission

## The rule in one paragraph

Submit an original PDF in Springer LNCS style through the conference portal. The page limit is 14 pages excluding references. The review is single-blind, so author names need not be hidden. The paper must not be simultaneously submitted to another journal or conference. Supplementary material is suggested to be hosted separately and cited. Authors are pointed to Springer's Code of Conduct and AI Authorship Policy. These are the 2026 rules, read on 2026-12-14 from https://ppsn2026.disi.unitn.it/.

## Sweep

```bash
F=paper.pdf; LIMIT=14
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(References|REFERENCES|Bibliography) *$' && r=$p
done
echo "pages $n; references heading on page ${r:-not found}"
[ -n "$r" ] && [ "$r" -gt "$((LIMIT+1))" ] && echo "LOOK: body may run past $LIMIT pages before the references"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The heading test is a guide. Open the PDF to confirm that the body ends by page 14 and that only references follow.

## What the script cannot see

- Whether the LNCS class was altered.
- Whether the abstract and keywords are in the template's format.
- Whether the supplement link is stable.
- Whether the paper complies with Springer's AI Authorship Policy.

## Form checklist

- Original and not simultaneously submitted elsewhere.
- Within 14 pages excluding references.
- Supplementary material hosted separately and cited.
- Springer's Code of Conduct and AI Authorship Policy read.
- Authors and affiliations present, since single-blind review does not require hiding them.
- All references verified.

## Output

```text
[PPSN submission] ready / blocked by <items>
[Pages] body <n>/14 excluding references [LNCS unchanged] yes/no
[Supplement cited with a stable id] yes/no/n.a. [AI policy read] yes/no
```

## Reverify each cycle

- The page limit, the blind policy and the portal instructions.
