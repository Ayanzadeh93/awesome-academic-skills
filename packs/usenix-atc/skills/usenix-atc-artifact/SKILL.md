---
name: usenix-atc-artifact
description: Use when preparing USENIX ATC artifact evaluation: optional evaluation of accepted papers with three badges (Available, Functional, Results Reproduced), single-blind review in two phases, a README with a 30-minute getting-started section, accepted formats and a two-page artifact appendix. Does not package code.
---

# USENIX ATC artifacts

## What the call states

Read on 2026-12-15 from https://www.usenix.org/conference/atc25/call-for-artifacts (2025 cycle; the 2026 pages were not available).

- Optional evaluation for (conditionally) accepted papers, run with OSDI '25. Contact: the AEC address in the call.
- 2025 dates: registration 5 May, submission 9 May (8:59 pm PDT), kick-the-tires response 10 to 17 May, decisions 30 May, final papers 3 June. A contact author must answer questions promptly.
- Badges: Artifacts Available (permanent, public, for example Zenodo with a DOI, FigShare, Dryad, Software Heritage, GitHub or GitLab, "not personal webpages"), Artifacts Functional (documentation, completeness, exercisability) and Results Reproduced (main results obtained within tolerance).
- Review is single-blind and in two phases: kick-the-tires, then full evaluation. Artifacts are held in confidence. No tracking or analytics on artifact sites during evaluation.
- Package: the accepted paper, the artifact and a README with "Getting Started Instructions" (basic functionality within about 30 minutes) and "Detailed Instructions". Make claims concrete. Formats: source code, VM or container (OVF or Docker), binary installer, live web instance, or internet-accessible hardware. Paper proofs and physical objects are not accepted.
- Submitting an artifact does not oblige you to publish it, though publishing is encouraged. Passing papers get badges on page 1 and may add an artifact appendix of up to two pages.

## Prepare (advice)

| Item | Aim |
|---|---|
| Getting started | A tiny example that runs in minutes |
| Claims table | Each claim, the script that tests it, expected output and tolerance |
| Hardware | State or provide remote access |
| Dependencies | Pinned in a container |

## Output

```text
[Badges targeted] available/functional/reproduced [Getting-started example under 30 min] yes/no [Claims mapped to scripts] yes/no [Archive with DOI] yes/no [Contact author reachable] yes/no
```

## Reverify each cycle

- The artifact call, its dates and badge definitions.
