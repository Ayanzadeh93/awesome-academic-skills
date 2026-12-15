---
name: disc-camera-ready
description: Use when preparing the DISC camera-ready due 19 August in the 2026 cycle: LIPIcs guidelines, 15 pages excluding references or 5 pages for a brief announcement, authors restored, AI disclosure, a full version on arXiv and one presenter with full registration. Does not edit the paper.
---

# DISC camera-ready

## What the 2026 call states

- Camera-ready due 19 August 2026.
- Proceedings are published by LIPIcs. "The final version of the paper has to be formatted following the LIPIcs guidelines."
- Regular papers have 15 pages in the proceedings, excluding references. Brief announcements have 5 pages "including everything".
- "If more space is needed, the authors are encouraged to post the full version e.g. on arXiv and refer to it in their paper."
- Accepted papers and brief announcements "must be presented by one of the authors, with a full registration and according to the final schedule".
- Extended versions of selected papers are considered for a special issue of Distributed Computing, and the best paper for the Journal of the ACM.

Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/. The call does not describe the copyright or licence form. Use the acceptance email and the LIPIcs instructions.

## Checklist

1. Apply reviewer points and the changes you promised in the rebuttal.
2. Restore authors and affiliations following the LIPIcs author guidelines. The submission used the `anonymous` class option, and removing it is the usual route, but confirm in the LIPIcs instructions.
3. Cut to 15 pages excluding references (5 pages for a brief announcement) and move the rest to a full version.
4. Keep the "Brief Announcement: " title prefix where it applies.
5. Keep the AI disclosure if generative AI created new content.
6. Verify every reference.
7. Post the full version and cite it.
8. Register one presenting author with full registration.

## Sweep

```bash
F=final.pdf; LIMIT=15   # use 5 for a brief announcement, counted on all pages
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}'); r=""
for p in $(seq 1 "$n"); do t=$(pdftotext -layout -f "$p" -l "$p" "$F" -)
  [ -z "$r" ] && echo "$t" | grep -qE '^ *(References|REFERENCES|Bibliography) *$' && r=$p
done
echo "pages $n; references heading on page ${r:-not found}"
[ -n "$r" ] && [ "$r" -gt "$((LIMIT+1))" ] && echo "LOOK: body may exceed $LIMIT pages before the references"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

For a brief announcement the limit counts everything, so compare the total page count with 5.

## Output

```text
[Reviewer points applied] yes/no [Authors restored per LIPIcs] yes/no [Pages] <n>/15 excl. refs or <n>/5
[Full version posted] yes/no [Presenter registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The camera-ready date, the page limits and the LIPIcs guidelines.
