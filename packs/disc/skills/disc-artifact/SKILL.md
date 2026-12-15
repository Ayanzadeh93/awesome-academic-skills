---
name: disc-artifact
description: Use when a DISC submission has software or data and you ask whether an artifact track exists. The 2026 call describes none, so this covers publishing code safely, the brief announcement for a software distribution and anonymity. Does not invent an evaluation badge.
---

# DISC artifact

## What the pages say

The 2026 call describes no artifact evaluation, no badges and no code-submission step. It mentions software in one place: a brief announcement "may also be used to announce a software distribution". Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/. If the submission system or a later notice offers an artifact step, follow it and ignore this skill.

## Choices

| Situation | Action |
|---|---|
| The paper's claims rest on code | Describe the implementation fully in the paper. Keep the repository ready |
| The software is the contribution | Consider a brief announcement, 5 pages, title starting "Brief Announcement: " |
| The code reveals your identity | Do not link it in the anonymous PDF unless it is anonymised |
| The paper is a proof-only result | No artifact is needed |

## Anonymity

The review is relaxed double-blind. The call says nothing should be done in the name of anonymity "that weakens the submission or makes the job of reviewing the paper more difficult". If a link helps a reviewer, use an anonymised repository or ask the PC chair. Posting the paper and code on arXiv or other repositories is allowed, but do not put the identifying link inside the submission.

## Preparing the repository anyway

- A README that states the build, the run command and the expected output.
- Pinned versions of dependencies and the platform tested.
- Scripts that regenerate each figure and table.
- A licence.
- A tagged release whose identifier you can cite in the camera-ready.

This list is community advice. The call gives no format.

## After acceptance

The final version follows LIPIcs. The call does not say whether code links are allowed in it. Check the LIPIcs author instructions and the acceptance email.

## Output

```text
[Artifact step in the call] none described / <as shown>
[Code reachable without identity] yes/no/n.a. [Brief announcement chosen for software] yes/no/n.a.
```

## Reverify each cycle

- Whether the next call adds an artifact or software track.
