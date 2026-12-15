---
name: asiacrypt-reproducibility
description: Use when making an Asiacrypt paper and its results reproducible: what the call states about review-window verifiability, artifacts for accepted papers, the IACR artifact archive and the three badges, and how to prepare the repository before acceptance. Does not run the artifact.
---

# Asiacrypt reproducibility

## What the 2026 pages state

- The call says: "To encourage open and reproducible research, authors of accepted papers will be invited to submit artifacts associated with their papers, such as software or datasets, for review." The review is "a collaborative process between authors and the artifact review committee", and artifacts that pass "will be archived on the IACR artifact archive" at artifacts.iacr.org.
- Artifact evaluation is optional ("Each evaluation is optional") and is for accepted papers. The artifact call says the goals are to improve functionality and reusability and "sufficient documentation to allow such attempts after many years have passed". It says the goal "is not to verify the scientific claims in the accepted paper".
- Dates in the artifact call: submissions 15 October 2026, notification 30 November 2026.

Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/callforpapers.php and https://asiacrypt.iacr.org/2026/artifacts.php.

## Before submission

| Task | Why |
|---|---|
| Keep code, scripts and parameter files in one repository from the start | The artifact is built from it |
| Pin dependency versions and record the platform | The artifact call lists both |
| Script the path from raw output to every table in the paper | The Functional and Reproduced badges ask for it |
| Decide what can be public | The Available badge is about retrieval, nothing more |
| Do not link the repository in the anonymous submission unless anonymized | Anonymity applies to the PDF |

## The three badges

| Badge | What the AEC judges |
|---|---|
| Artifacts Available | The artifacts have been made available for retrieval. No requirement on functionality, correctness or documentation |
| Artifacts Functional | They meet expectations in documentation, completeness, exercisability and reusability |
| Artifacts Reproduced | The AEC can use them to obtain the main computational results within an allowed tolerance, so the main claims are validated |

## Output

```text
[Repository pinned and scripted] yes/no [Platform recorded] yes/no
[Badges targeted] Available / Functional / Reproduced / none [Public parts decided] yes/no
```

## Reverify each cycle

- The artifact call's dates, badge definitions and the archive location.
