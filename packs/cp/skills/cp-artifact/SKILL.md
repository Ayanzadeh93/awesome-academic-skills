---
name: cp-artifact
description: Use when packaging code, models and data for a CP paper. The 2026 call describes no artifact-evaluation track, so this covers an anonymised mirror at submission, a persistent archive after acceptance and a reader-ready README. Does not claim a badge.
---

# CP artifact

## What the call says

The 2026 call describes no artifact-evaluation committee, badges or deadline. It mentions supplemental material, for example experimental results or code, which may be referenced if the link does not reveal the authors. Read on 2026-12-14 from https://satlive.org/2026/01/20/cp26-cfp.html. Do not write that your artifact was "evaluated" unless the live call for your edition says so.

## At submission

| Item | Practice |
|---|---|
| Hosting | An anonymising mirror, as in the call's example |
| Content | Models, instances or generators, solver configuration, scripts, raw logs |
| README | Build and run commands, expected time, how to regenerate tables |
| Identity | Names removed from history, headers, paths and logs |

## After acceptance

Publish a persistent version.

| Item | Practice |
|---|---|
| Archive | A repository that assigns a persistent identifier |
| Tag | A version tag that matches the paper |
| Licence | One that allows reuse |
| Link in the paper | In the final version, near the experiments |

## README structure

1. What the artifact contains and which sections of the paper it supports.
2. Requirements: operating system, solver versions, memory.
3. A quick test of a few minutes with expected output.
4. The full experiment commands with expected time.
5. How to run on a new instance or a new model.
6. Known limits.

## Solver and model portability

CP work often depends on a solver and a modelling language. Say which versions were used, and give a pinned container if you can. If a commercial solver was used, say what a reader without it can still run.

## Check before sharing

```bash
git status --short
git log --format='%an %ae' | sort -u        # identities in history, anonymise before the submission mirror
grep -R -n -i -E 'Surname|University of X|your-lab' . || echo "no identifying string found"
```

## Output

```text
[Anonymous mirror used at submission] yes/no [Identity search clean] yes/no
[Persistent archive after acceptance] <id or none> [Tag matches the paper] yes/no
[Quick test and full commands in README] yes/no
```

## Reverify each cycle

- Whether the call adds an artifact track.
