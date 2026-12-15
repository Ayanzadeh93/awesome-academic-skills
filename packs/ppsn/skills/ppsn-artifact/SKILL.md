---
name: ppsn-artifact
description: Use when packaging code and data for a PPSN paper. The 2026 pages describe no artifact evaluation, so this covers an archive cited in the paper, a README and a version tag. Does not claim a badge or evaluation.
---

# PPSN artifact

## What exists

The 2026 PPSN pages describe no artifact-evaluation process, deadline or badge. They suggest hosting supplementary material separately, for example on Zenodo, and citing it in the paper. Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/. Do not write in your paper that the artifact was "evaluated".

## What to release

| Artifact | Contents |
|---|---|
| Algorithm implementation | Source for the proposed method and the baselines you implemented, with a licence |
| Experiment setup | Configuration files, seeds, benchmark references |
| Raw data | Per-run results, logs, evaluation counts |
| Analysis | Scripts for tables, plots and statistics |
| Documentation | README with commands and expected outputs |

## Archive and cite

| Step | Action |
|---|---|
| Deposit | A repository that assigns a persistent identifier, such as Zenodo |
| Tag | The version used in the paper |
| Licence | One that allows reuse |
| Cite | In the paper, near the experiments |

## README structure

1. What the archive contains and which paper sections it supports.
2. Requirements and installation.
3. A quick test with expected output.
4. Commands for each experiment with expected time and budget.
5. How to run the method on a new problem.
6. Limits and known issues.

## Libraries and frameworks

If your method plugs into a benchmarking framework or an optimization library, say which version, and keep the interface so others can run it on the same benchmarks.

## Check before sharing

```bash
git status --short
git log --oneline | head -3
grep -R -n -E 'password|token|secret|/home/[a-z]+' . || echo "no private strings found"
```

Review is single-blind, so identity need not be removed, but private strings should be.

## Output

```text
[Archive id and tag] <id, tag> [Licence] <name> [README with quick test] yes/no
[Cited in the paper] yes/no [No claim of artifact evaluation] yes/no
```

## Reverify each cycle

- Whether the next call adds artifact evaluation.
