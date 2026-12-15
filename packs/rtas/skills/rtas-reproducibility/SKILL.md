---
name: rtas-reproducibility
description: Use when making an RTAS paper repeatable: platform and kernel configuration, task sets and traces, analysis inputs, a package for the optional artifact evaluation and an anonymous supplement uploaded to HotCRP. The call has no checklist. Does not run a checker.
---

# RTAS reproducibility

## What the 2027 pages state

- There is an "optional Artifact Evaluation process for accepted papers that assesses the reproducibility of the work". Authors "are strongly encouraged to submit a repeatability package". GitHub supports anonymous repositories for conference evaluation.
- Reviewers may receive "source code, data sets, proofs, and short demo videos" as supplementary material, uploaded to HotCRP as a PDF or ZIP of at most 600 MB, with no direct URLs in the paper to personal websites, GitHub repositories or cloud storage.
- The pages give no reproducibility checklist and no artifact criteria.

Read on 2026-12-15 from https://2027.rtas.org/cfp/ and https://2027.rtas.org/submission/. The artifact-evaluation page itself held only the sentence "This is the artifact evaluation page." The items below are advice.

## What a repeater needs

| Item | Provide |
|---|---|
| Platform | Board or machine, firmware, operating system, kernel build and boot parameters |
| Configuration | Frequency governor, isolation and pinning, interrupts, real-time priorities |
| Inputs | Task sets, traces, request generators, seeds |
| Software | Versions of the compiler, libraries and the system under test |
| Procedure | The exact commands to build, run and collect timing data |
| Analysis | Scripts that turn raw timing data into each figure and table |
| Expected result | The numbers or the range a repeater should obtain, with the platform noise to expect |

## Timing-specific cautions

- State which results depend on the platform and which do not.
- State the measurement overhead and the clock used.
- Report the number of runs and the variation between runs.
- If hardware is rare, say so and offer a way to check the analysis part without it.

## The package

1. Put code, scripts and data in one anonymous repository or archive.
2. Write a README that gets a repeater from clone to first result.
3. Pin versions and provide a container or build file where possible.
4. Run the whole procedure on a clean machine once.
5. Upload the supplement to HotCRP and keep the paper free of identifying links.

## Output

```text
[Platform and configuration documented] yes/no [Inputs and seeds provided] yes/no
[Scripts regenerate figures] yes/no [Clean-machine run done] yes/no [Supplement anonymised] yes/no
```

## Reverify each cycle

- Whether the artifact-evaluation page gains criteria, a form or a committee.
