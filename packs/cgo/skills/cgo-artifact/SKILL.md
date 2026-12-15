---
name: cgo-artifact
description: Use when preparing a CGO 2027 artifact: the mandatory route for tool papers, the optional route for accepted papers, the two-page Artifact Appendix before the references, single-blind review, containers, badges and the clarification and author-response periods. Does not promise a badge.
---

# CGO artifact

## Who submits

| Paper type | Artifact |
|---|---|
| Tool | Mandatory. Successful evaluation is a requirement for final acceptance, and authors of conditionally accepted tool papers must submit |
| Standard research | Optional for accepted papers, voluntary and does not influence acceptance, unless the paper was conditionally accepted subject to passing AE |
| Practical experience | Encouraged, not required. The PC may accept conditionally subject to passing AE |

Authors of accepted papers can submit within one week of acceptance, and are asked to say at paper submission whether they intend to. Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-artifact-evaluation and https://2027.cgo.org/track/cgo-2027-papers.

## Dates (AoE)

| Round | Submission | Clarification | Notification |
|---|---|---|---|
| R1 | 1 Sep 2026 | 5 to 9 Oct 2026 | 18 Oct 2026 (updated) |
| R2 | 16 Nov 2026 | 10 to 12 Dec 2026 | 18 Dec 2026 |

## Submission

- The accepted paper, extended with an Artifact Appendix that links to and describes the artifact. The appendix is up to two pages and goes before the References section.
- Review is single-blind, so include author details.
- The page says the appendix template is from the ASPLOS 2027 artifact evaluation (updated 13 November 2026 after ctuning.org issues), and mentions the ctuning.org template and guidance.
- Package the artifact in one stand-alone container or VM, for example Docker, Singularity, VirtualBox or Vagrant, with all dependencies.
- For custom hardware or proprietary software, contact the AE chairs before the submission.
- Be available through the evaluation period for technical clarifications.

## Evaluation

At least two evaluators assess each artifact. Authors and evaluators communicate anonymously to solve technical difficulties. The author response period addresses concerns raised, responds to reviews and can provide updates to the artifact or its appendix before the camera-ready deadline.

## Badges

A paper can receive up to three, one of each type.

| Badge | Meaning |
|---|---|
| Artifacts Available | Publicly accessible in an archival repository such as Zenodo, figshare or Dryad. Personal pages and GitHub are not sufficient. Awarded by the publisher on a link, without audit |
| Artifacts Evaluated, Functional | Documented, consistent, complete, exercisable, with evidence of verification and validation |
| Artifacts Evaluated, Reusable | All of Functional, plus very careful documentation and structure that facilitate reuse, following the norms of the community |
| Results Validated and Reproduced | Main results obtained by a person or team other than the authors, within an acceptable tolerance, using in part the authors' artifacts |

The AE page states distinguished artifact awards go to up to 10% of artifacts.

## Output

```text
[Route] mandatory (tool) / optional / conditional [Round] R1 / R2
[Artifact Appendix at most 2 pages before References] yes/no
[Container or VM] yes/no [Hardware or proprietary contact made] yes/no/n.a.
[Badges applied for] <list> [Archive for Available] <id or none>
```

## Reverify each cycle

- The AE dates, template source and badge definitions.
