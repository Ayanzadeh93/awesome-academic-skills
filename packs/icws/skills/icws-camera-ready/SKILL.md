---
name: icws-camera-ready
description: Use when preparing an accepted ICWS paper: the IEEE camera-ready template, the camera-ready and registration date, a paper designator on every registration, the copyright release with optional Open Access, an AI-content disclosure and IEEE compliance checks. Does not state procedures the pages omit.
---

# ICWS camera-ready

## What the 2026 pages state

Read on 2026-12-15 from https://services.conferences.computer.org/2026/info-for-authors/ and https://services.conferences.computer.org/2026/icws/icws-call-for-papers/.

- Camera-ready and registration: 31 May 2026 on the call page, 7 June 2026 on the authors page. The authors page links a camera-ready instructions page.
- "Every paper must be registered with a correct paper designator", the conference acronym, the paper type and the EasyChair number. For ICWS: `CWS_REG_#` (regular), `CWS_SHT_#` (short), `CWS_WIP_#` (WIP) and `CWS_INV_#` (invited). The designator must be given at registration and camera-ready so the paper is marked "Paid" and filed in the right proceedings.
- "Authors with two or more papers must register each paper separately. Papers with no registration will be removed from the conference proceedings in IEEE Xplore."
- Copyright: authors transfer copyright to IEEE and choose Open Access or not during the copyright release. The Open Access charge is $640 for IEEE members and $800 for non-members.
- IEEE Publications runs policy-compliance checks on camera-ready copies, and papers with "substantial previously published material with little new research contribution" may be excluded.
- AI-generated content is disclosed in the acknowledgments, naming the system and the sections concerned.
- Preprints on arXiv, TechRxiv, an employer's site or a personal site may stay, with the IEEE copyright notice added once the paper is published.

## Checklist

1. Apply the reviewer points. If conditionally accepted as short, cut to 4 to 6 pages.
2. Use the camera-ready template, restore authors and add the AI disclosure if needed.
3. Register with the correct designator, one registration per paper.
4. Complete the copyright release and the Open Access choice.
5. Update any posted preprint with the IEEE copyright notice.
6. Verify every reference.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the limit in the camera-ready instructions)"}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Reviewer points applied] yes/no [Designator] <CWS_xxx_#> [Registered separately] yes/no [Copyright and OA decided] yes/no [AI disclosure] yes/no/n.a.
```

## Reverify each cycle

- The camera-ready date, the designator format and the open-access fee.
