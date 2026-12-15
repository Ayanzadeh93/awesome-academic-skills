---
name: cgo-camera-ready
description: Use when preparing the CGO 2027 camera-ready: ACM Open Access and APC rules, ORCIDs, the official publication date and patents, artifact appendix and badges, and removing the Tool or Practical prefix. Does not state a camera-ready date or page limit, which the pages read do not give.
---

# CGO camera-ready

## What the 2027 call states

- Authors must have an ORCID to complete the publishing process.
- The `Tool:` and `Practical:` title prefixes can be removed in the final camera-ready paper.
- Since 1 January 2026 ACM publications are fully open access. Authors choose between ACM Open, which requires the corresponding author to be affiliated with a participating institution, or paying an Article Processing Charge. APC pricing for 2027 conferences was under review and to be finalised in June. Authors from non-participating institutions pay an APC unless they qualify for a waiver.
- The official publication date is when the proceedings appear in the ACM Digital Library, which may be up to two weeks before the first day of the conference. It affects deadlines for patent filings related to published work.
- Artifacts that pass evaluation get a seal or badge printed on the paper. Authors may list updates to the artifact or appendix before the camera-ready deadline in the response period.
- Accepted papers are encouraged to be presented in person, and remote presentation is allowed for authors who cannot travel for reasons beyond their control.

Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers and https://2027.cgo.org/track/cgo-2027-artifact-evaluation. The pages read give no camera-ready date or page limit, so use the acceptance instructions.

## Checklist

1. Apply reviewer and conditional-acceptance requirements. If acceptance was conditional, confirm that every condition is met, including artifact evaluation when required.
2. Switch the ACM template from review and anonymous to the final options, and restore authors and affiliations.
3. Remove the `Tool:` or `Practical:` prefix if you wish.
4. Check ORCIDs for every author, and the rights and open access choices in the ACM form.
5. Add the Artifact Appendix before the References if you take the artifact route.
6. Check every reference. The call holds authors responsible for fabricated or inaccurate data or references.
7. Run the sweep.
8. Plan travel or a remote presentation request.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext "$F" - | grep -niE 'anonymous' | head -3
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Patents

If you plan a patent filing, the publication date matters. Check it with your institution before the proceedings go online.

## Output

```text
[Conditions met] yes/no/n.a. [Final template options] yes/no [ORCIDs complete] yes/no
[ACM open access route] ACM Open / APC / waiver [Artifact appendix placed] yes/no/n.a.
[Sweep clean] yes/no
```

## Reverify each cycle

- The ACM open-access and APC statements.
