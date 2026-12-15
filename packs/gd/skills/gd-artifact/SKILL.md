---
name: gd-artifact
description: Use when a GD submission has a tool, library or dataset and you ask whether an artifact track exists. The 2026 call describes none, though Track 2 welcomes tools and libraries, so this covers describing them in the paper and the contest. Does not invent a badge.
---

# GD artifact

## What the pages say

The 2026 call has no artifact evaluation, no badges and no code-submission step. Track 2 does cover "the development and/or evaluation of related libraries and tools" and "interfaces, methods, and high-quality tools for interacting with graphs and networks", so a tool is a legitimate subject of a paper. Read on 2026-12-15 from https://graphdrawing.github.io/gd2026/pages/cfp. If the submission system offers an artifact step, follow its instructions.

## Choices

| Situation | Action |
|---|---|
| The paper's claims rest on a tool | Describe it in the text: purpose, interface, data model, algorithms and limits |
| The tool is the contribution | Submit to Track 2 and evaluate it, for example with a performance study or a user study |
| Late-breaking tool demo | A poster may suit it. It may also appear elsewhere |
| A contest entry | The Graph Drawing Contest is a separate event. Its details are on the contest website |
| The repository reveals identity | Do not link it in the anonymous PDF unless it is anonymised |

## Contest

"The traditional Graph Drawing Contest is held before and during the conference." Winning submissions are invited by the contest committee to submit a contest contribution of up to 100 lines, which appears in the proceedings. The contest deadline in 2026 was 5 August. Take the rules from the contest website, which the call points to.

## Preparing a repository

This is advice. The call gives no format.

- A README with build steps, a run command, and an example input and output.
- A license.
- Pinned versions of libraries and the platform tested.
- Scripts that regenerate figures and tables.
- A tagged release for the camera-ready.

## Anonymity

The paper review is lightweight double-blind. A reviewer may not be able to judge a tool from a description alone. Use an anonymised repository, or ask the PC chairs, rather than a link that names the authors.

## Output

```text
[Artifact step in the call] none described / <as shown> [Tool described in the paper] yes/no/n.a.
[Link anonymised or omitted] yes/no [Contest entry planned] yes/no/n.a.
```

## Reverify each cycle

- Whether the next call adds an artifact or software step.
