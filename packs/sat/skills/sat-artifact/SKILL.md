---
name: sat-artifact
description: Use when preparing the publicly available artifact that the SAT call expects with a tool paper: usage description or manual, versions, licence and an archive with a persistent identifier. The 2026 call describes no separate artifact-evaluation track or badges. Does not promise a badge.
---

# SAT artifact

## What the call says

"It is expected that a tool paper is accompanied by a publicly available artifact with a usage description or manual." The same call strongly encourages sharing data and implementation for experimental papers. It describes no artifact-evaluation committee, no badges and no artifact deadline. Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp.

So, for SAT, the artifact is part of the paper's credibility. Do not tell readers that it was "evaluated" or "badged" unless the live call for your edition says it is.

## Minimum contents

| Item | Practice |
|---|---|
| Source and build recipe | The version reported in the paper, buildable from a clean machine |
| Binary or container | A pinned image with explicit commands |
| Manual | Input format, options, output format, exit codes, one worked example |
| Licence | A licence that allows reuse, or a statement of the restriction |
| Instances and scripts | The benchmarks, or a pinned fetch script, and scripts for the paper's tables |
| Version tag | A git tag matching the paper |
| Persistent identifier | An archive entry with a DOI |

## Manual structure

1. What the tool does, in two sentences.
2. Build and install.
3. A first run on a tiny instance with expected output.
4. All options with defaults.
5. Reproducing the paper's results.
6. Known limits and how failures are reported.

## For a previously presented tool

The call expects significant and clear enhancements over the earlier version. List the changes in a CHANGELOG and mention it in the manual, so a reader can see what the new paper adds.

## Check before submission

```bash
git status --short                         # clean tree
git describe --tags --exact-match          # tag matches the paper
docker build -t tool . && docker run --rm tool --help
```

The commands are examples. Replace them with the build of your tool.

## Single-blind

Review is single-blind, so the artifact link can show authors. For the submission, the link must be reachable by reviewers during the whole review period.

## Output

```text
[Public artifact URL] <url> [Version tag] <tag> [Manual present] yes/no
[Clean build tested] yes/no [Licence] <name> [Persistent identifier] <id or none>
[Enhancements over earlier versions listed] yes/no/n.a.
```

## Reverify each cycle

- Whether the call adds an artifact-evaluation track.
