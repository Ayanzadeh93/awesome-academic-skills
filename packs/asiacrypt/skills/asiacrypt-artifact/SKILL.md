---
name: asiacrypt-artifact
description: Use when preparing an Asiacrypt artifact for the optional artifact evaluation of accepted papers: submission and notification dates, the three badges, the evaluation aspects, what to bundle for software, hardware and data, and archiving at artifacts.iacr.org. Does not run the artifact.
---

# Asiacrypt artifact

## The 2026 call for artifacts

Asiacrypt 2026 "aims to support open and reproducible research within the field of cryptography", and authors of accepted papers "are invited to submit associated artifacts, such as software or datasets, for review and archiving". Dates: submissions Thursday 15 October 2026, notification Monday 30 November 2026. Artifacts that pass "will be publicly archived by the IACR at artifacts.iacr.org". Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/artifacts.php. The page does not state a submission site, a size limit or a blind-review mode, so use the instructions sent to authors.

## Badges

Authors can have their artifacts evaluated against three badges, each optional. The system "broadly follows the conventions established in recent years in security research conferences such as USENIX Security and NDSS".

| Badge | Judged by the AEC |
|---|---|
| Artifacts Available | Retrievable. No further requirement |
| Artifacts Functional | Documentation, completeness, exercisability, reusability |
| Artifacts Reproduced | Main computational results obtained independently within an allowed tolerance |

The functional aspects, as the page words them: Documentation (can readers exercise it), Completeness (all key components of the paper), Exercisability (scripts and data to run the experiments, and the software runs), Reusability (quality for extension and reuse).

## What to bundle

| Kind | Contents the page lists |
|---|---|
| Software implementation | Source, dependencies with versions, test harness, build and run instructions, the platform of the paper's results, scripts to turn harness output into summary statistics |
| Hardware or physical attack | Precise description of the equipment, source of any software, dependencies, build and run or attack instructions, scripts to interpret results |
| Data or other non-code artifact | Documents in a widely used non-proprietary format such as PDF, ODF, HTML or text, and machine-readable data |

The page says the aim is "sufficient functionality of the artifact to enable a research team to attempt to reproduce the results, as well as sufficient documentation to allow such attempts after many years have passed".

## Checklist

1. Fresh-machine run from the written instructions only.
2. Every table and figure in the paper maps to a script and an expected output.
3. License and a stable archive with a version tag.
4. A short README stating time and hardware for each step.
5. Remember the process is "collaborative" and aims to improve the artifact, so answer reviewer questions quickly.

## Output

```text
[Badges targeted] <list> [Fresh-machine run passed] yes/no [Table-to-script map] yes/no
[Archive and license ready] yes/no [Authors reachable during evaluation] yes/no
```

## Reverify each cycle

- The dates, the badge definitions and the submission instructions for the next edition.
