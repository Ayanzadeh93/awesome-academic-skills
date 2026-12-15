---
name: icws-workflow
description: Use when planning an ICWS submission against the 2026 schedule: one paper deadline with an extension, notification, camera-ready and registration, plus the separate registration rules and paper designators. Plans backwards from the dates. Does not write the paper.
---

# ICWS workflow

## The 2026 dates

Read on 2026-12-15 from https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and https://services.conferences.computer.org/2026/info-for-authors/. The conference is 13 to 18 July 2026 in Sydney.

| Step | Date |
|---|---|
| Paper submission | 8 March 2026 |
| Paper submission, extended and firm | 22 March 2026 |
| Acceptance notification | 10 May 2026 |
| Camera-ready and registration | 31 May 2026 on the call page, 7 June 2026 on the authors page |

The two pages disagree on the camera-ready date. Treat the earlier one as binding until the acceptance email says otherwise. A separate track for Chair's and Invited papers had other dates, and workshop papers were due 24 May.

## Plan backwards

1. Ten weeks before: choose the theme and paper type (regular 7 to 10 pages, short 4 to 6, WIP up to 3).
2. Six weeks before: freeze the authors, since "the list of authors cannot be changed after the submission deadline".
3. Four weeks before: anonymize, using the third person for prior work or blinded references.
4. Submission day: upload a single PDF with five to eight keywords, no embedded videos, through EasyChair.
5. After 10 May: apply review points, choose Open Access or not at the copyright step, and register.

## Decisions to make once

- Whether to include optional artifacts. They go in an EasyChair field with a PDF description.
- Whether to post a preprint. IEEE allows arXiv, TechRxiv and similar, but the submission must still follow the anonymization rules.
- Whether to pay the Open Access fee ($640 for IEEE members, $800 for non-members), decided during the copyright release.

## Output

```text
[Type and theme] <type> <theme> [Authors frozen] yes/no [Preprint decision] yes/no [Camera-ready date assumed] <date>
```

## Reverify each cycle

- Every date, since the two pages may still differ.
