---
name: dsn-artifact
description: Use when preparing a DSN artifact for accepted papers: IEEE Xplore badges Available, Reviewed and Reproducible, Zenodo or Figshare archiving, single-blind evaluation, kick-the-tires, the Distinguished Artifact Award and the 2027 dates. Does not run the artifact.
---

# DSN artifact

## The 2027 call for artifacts

Authors of every accepted research-track paper, in all categories, can submit code and datasets. Evaluation is optional and "does not affect the acceptance decision for the paper". DSN is IEEE-sponsored, so artifacts earn the IEEE Xplore reproducibility badges. Read on 2026-12-15 from https://dsn2027-berlin.github.io/call-for-artifacts/.

| Date (AoE) | Step |
|---|---|
| 2 Dec 2026 | Intent and type declared with the paper submission |
| 18 Mar 2027 | Paper notification |
| 25 Mar 2027 | Artifact submission deadline, one week after notification |
| 1 Apr 2027 | End of kick-the-tires |
| 22 Apr 2027 | Badge decisions and the Distinguished Artifact Award notification |

## Badges

| Badge | What the committee certifies | Also implies |
|---|---|---|
| Available | Complete, consistent with the paper, archived so others could reproduce | none |
| Reviewed | Complete, runs, produces the outputs the paper describes | Available |
| Reproducible | An independent evaluator regenerated the paper's computational results | Reviewed, Available |

The Replicated badge is reserved for independent replication studies and is not awarded here.

## Submission

Submit through EasyChair, selecting "DSN 2027 - Artifacts Track". The artifact must be archived on Zenodo or Figshare, which issue a DOI. "Submissions hosted only on GitHub or another software development platform are not accepted." Evaluation is single-blind. Artifacts are evaluated "only after the research track has made its acceptance decisions".

## Evaluator checklist from the call

- Available: DOI archive, completeness, user documentation, a license that lets others reuse and extend.
- Reviewed: configuration and installation documented, a minimal working example, documented internals.
- Reproducible: the documentation lists which claims are reproduced and how, experiments run automatically within reasonable effort and compute, results support the claims.

## Practice from the call

VMs and containers are welcome with their build sources. Keep dependencies minimal. Give step-by-step instructions tested on a clean machine, with expected output and estimated human and compute time. For special hardware, offer a community testbed or remote access without revealing evaluators' identities. For long experiments, give a sampled subset.

## Process

Kick-the-tires: access, build and run a minimal example, with fixes allowed. Full evaluation: communication limited to reading results and minor fixes. Decision: badges with feedback. Authors must be quickly available. All submitted artifacts compete for the Distinguished Artifact Award, at most one, possibly none.

## Output

```text
[Badges targeted] Available / Reviewed / Reproducible [Zenodo or Figshare DOI] yes/no [Clean-machine run passed] yes/no
[Minimal example and shortcut subset] yes/no [Ready by 25 Mar 2027] yes/no
```

## Reverify each cycle

- Dates, badge definitions and the hosting rule.
