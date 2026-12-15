---
name: sdm-camera-ready
description: Use when preparing an accepted SDM paper: archival SIAM proceedings available on the SIAM site, and no camera-ready date, page extension, copyright or registration rule in the call copy. Reports blockers. Does not edit.
---

# SDM camera-ready

## What the call states

Read on 2026-12-15 from the SDM'26 call for contributions as posted by the SIAM SDM publicity chairs on 30 March 2026 to the IFI-CI-Event mailing list (https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html). The official siam.org call page could not be read from this environment, so this is a copy of the call, not the page itself. The next edition's call wins.

- "The proceedings of the conference are published in archival form and are also made available on the SIAM Web site."
- The call copy gives no camera-ready date, final page limit, copyright form, anonymity-removal step or registration rule. Take them from the decision email and SIAM's proceedings instructions.
- The macro page named in the call is SIAM's proceedings page; it was not read for this skill.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (compare with the limit in the decision email)"}'
pdfinfo "$F" | grep -iE '^(Author|Title):'
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

## Output

```text
[SDM camera-ready] ready / blocked by <items>
[Instructions in decision email followed] yes/no [Deadline] <date> [Reviewer points applied] yes/no
```

## Reverify each cycle

- The decision email and SIAM's proceedings page.
