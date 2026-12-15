---
name: tacas-artifact
description: Use when preparing a TACAS 2027 artifact for OpenReview: the mandatory 29 October submission for tool and demo papers, the January voluntary route, the README and LICENSE contents, VM or Docker packaging, the smoke test and the open rebuttal. Does not promise a badge.
---

# TACAS artifact

## Who submits and when

| Paper type | Artifact | Deadline | Notification |
|---|---|---|---|
| Regular tool, tool demonstration | Mandatory. Expected to satisfy Functional and Available | 29 Oct 2026 | 22 Dec 2026 |
| Research, case study | Optional, after acceptance, reviewed only after acceptance | 11 Jan 2027 | 11 Feb 2027 |

All dates are AoE. Results of AE for tool and demo papers are considered in the paper review and rebuttal. Submission is through OpenReview. Read on 2026-12-14 from https://etaps.org/2027/conferences/ae-tacas/.

## Submission contents

- The paper submission number from EasyChair, in the designated field.
- The paper as uploaded to the PC.
- A ZIP archive containing a `LICENSE` that at least lets the AEC evaluate the artifact, and a `README` with:
  - a hyperlink to the artifact,
  - extra requirements such as proprietary software or special hardware,
  - detailed instructions for an early smoke test,
  - detailed instructions for use and for replicating the paper's results, with estimated resources and time if they are not trivial,
  - the badges you apply for, saying so if you are not applying for Reusable,
  - the platforms you tested, including host architecture (arm64 or amd64) and operating system.

## Packaging

Either the TACAS 2027 VM for VirtualBox (Ubuntu 26.04, amd64 and arm64 images, with build-essential, git, curl, cmake, clang, mono-complete, default-jdk, python3-full, python3-pip and ruby) or a Docker image. The 2026 VM is also accepted. If you use the VM, submit only your files, not a VM. For Docker, give explicit commands, since the call says not to assume all reviewers know Docker.

Reasonable network access is allowed, for example to install dependencies, but the main artifact must be in the archive, and external resources must be version pinned. Instructions should not depend on external tools' own instructions.

## Badges

The AEC decides among Available, Functional and Reusable and puts them on the title page of an accepted paper. Criteria in short:

| Badge | Evidence |
|---|---|
| Available | Archived with a DOI in a permanent repository, such as Zenodo, figshare or Dryad. GitHub alone is not sufficient |
| Functional | Works as described and reproduces all or almost all key results |
| Reusable | Documented, modular, easy to extend, for example APIs and instructions to add benchmarks |

The ETAPS badge page groups these as Artifacts Evaluated (Functional or Reusable), Artifacts Available and Results Validated, and says the categories are independent. A standard AE cannot award Replicated.

## Smoke test and rebuttal

Shortly after submission, reviewers run a smoke test. The AEC chairs may send one round of questions, and you may answer with clarifications only, with no changes to the artifact. After reviews, tool and demo papers have an open rebuttal (28 Nov to 4 Dec 2026) in which you can discuss with reviewers and propose minor fixes, accepted at the reviewers' discretion.

## Tips from the page

The artifact need not be anonymised, and you need not rename a tool. Provide a representative subset that runs in about 8 hours on a modern notebook, plus the full experiments.

## Exemptions

Possible for special hardware, extreme resource requirements or licensing. Contact the AEC chairs early.

## Output

```text
[Category] tool/demo mandatory / research or case-study voluntary
[Packaging] VM / Docker [Platforms tested] <list>
[README sections complete] yes/no [LICENSE allows evaluation] yes/no
[Badges applied for] <list> [DOI archive] <service, id>
```

## Reverify each cycle

- The AE dates, the VM version and the badge definitions.
