---
name: sat-reproducibility
description: Use when making a SAT result reproducible: data and implementation shared with the submission, the supplement format, tool-paper artifact and manual, pinned solver versions and checkable answers. Does not guarantee acceptance of any badge, since the call describes none.
---

# SAT reproducibility

## What the call asks

- Authors of papers reporting experimental results are strongly encouraged to make their data and implementation available with the submission.
- Tool papers are expected to be accompanied by a publicly available artifact with a usage description or manual.
- A supplement may contain detailed proofs, examples, software or detailed experimental data. It is consulted at the reviewers' discretion and is kept as confidential as the paper.

The 2026 call describes no separate artifact-evaluation process and no badges. Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp.

## Supplement format

The call says the supplement must be a single file: a zipped tarball (`.tar.gz` or `.tgz`), a gzipped file (`.gz`) or a zip archive (`.zip`).

```bash
tar czf supplement.tar.gz supplement/ && tar tzf supplement.tar.gz | head
sha256sum supplement.tar.gz
```

## What the archive holds

| Item | Practice |
|---|---|
| README | How to build, how to run, how to regenerate each table |
| Source | The exact version used for the paper, with a licence |
| Instances | The benchmark files or a script that fetches pinned versions |
| Solver versions | Binary or source with a build recipe |
| Raw logs | One line per run with outcome, time and memory |
| Scripts | Raw logs to tables and plots |
| Seeds | Written in the logs |

## Pin and test

Fix compiler, library and solver versions. Build in a clean container and run a smoke test of a few instances. Record the machine and operating system. Run the full table at least once from the archive.

## Check answers

A reproduction that cannot check answers is weak. Store models or proofs where the solver can produce them, and the commands that verify them. Proof logging and checking are common in the field and are advice here, not a requirement of the call.

## Long-term availability

For tool papers, host the artifact where it will stay available. A version tag in a public repository plus an archive with a persistent identifier is stronger than a link to a personal page. The call asks only for "publicly available", so this is advice.

## Output

```text
[Supplement one file in an allowed format] yes/no
[Data and implementation with the submission] yes/no
[README, scripts, raw logs] yes/no [Build tested in a clean container] yes/no
[Tool artifact public with a manual] yes/no/n.a.
```

## Reverify each cycle

- The supplement format and the tool-paper artifact expectation.
