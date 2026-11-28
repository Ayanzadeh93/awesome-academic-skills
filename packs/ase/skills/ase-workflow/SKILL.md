---
name: ase-workflow
description: Use when ordering a ASE paper from a frozen claim to the upload. Does not write the sections.
---

# ASE: workflow

Freeze the claim with `ase-topic-selection`. Then the evidence, related work, the submission audit, the response, and camera-ready.

The claim is about automating software engineering: analysis, design, testing, or maintenance of software. A data-availability statement is required. For the submission version of the research track, that statement had to sit inside the page limit. For camera-ready, it does not.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://conf.researchr.org/track/ase-2026/ase-2026-submission-instructions-and-policies
- https://www.acm.org/publications/proceedings-template

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from ICSE | The paper is in the wrong format | Rebuild from the call above |
| A claim ASE does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[ASE workflow] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- ASE 2026 instructions page: camera-ready research papers are 11 pages excluding references, plus 2 pages for the data availability statement and references. The same page does not state the submission cap in the excerpt used here. Open the research-track tab before you count the review PDF. Do not treat 11 as the submission cap.
- Read the current ASE response rule. Do not import an ICSE or CVPR rebuttal.
- Confirm whether this year has a poster. NIER and tools tracks have different lengths.
