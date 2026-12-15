---
name: ppsn-reproducibility
description: Use when making a PPSN result reproducible: code, configurations, seeds and raw results hosted separately, for example on Zenodo, and cited in the paper, as the site suggests for supplementary material. The pages read describe no artifact-evaluation process. Does not promise a badge.
---

# PPSN reproducibility

## What the site says

"If authors wish to include supplementary material, we suggest they host a separate document online (e.g., Zenodo) and cite it appropriately within the paper." The pages read describe no artifact-evaluation committee, no badges and no reproducibility checklist. Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/.

Review is single-blind, so a link need not be anonymised.

## What to publish

| Item | Practice |
|---|---|
| Code | The exact implementation used for the paper, with a version tag |
| Configurations | One file per experiment with every parameter |
| Seeds | The seeds for every run, or the rule that generates them |
| Raw results | Per-run outcomes: best value, evaluation counts, time |
| Scripts | Raw results to tables, plots and statistical tests |
| Environment | Language version, library versions, a container or lock file |
| Benchmarks | Suite version, instance files or a pinned fetch script |

## Archive

Deposit in a repository that assigns a persistent identifier, for example Zenodo, and cite it in the paper. A personal page or a plain code-hosting link can change. Tie the archive to the version in the paper.

## README structure

1. What the archive contains and the paper section each file supports.
2. Requirements and installation.
3. A quick test, a few minutes.
4. The full experiment commands with expected time.
5. How to regenerate each table and plot.
6. Known issues.

## Check

```bash
git status --short                       # clean tree
git describe --tags --exact-match        # tag matches the paper
python -m venv /tmp/chk && /tmp/chk/bin/pip install -r requirements.txt   # installs in a clean environment
```

The commands are examples. Replace them with the tools of your project.

## Stochastic reproduction

Say whether re-running with the same seeds gives identical results on the same platform, and what differs across platforms. Heuristics are stochastic, so say how much variation is normal.

## Output

```text
[Archive with persistent identifier] <id> [Cited in the paper] yes/no
[Seeds and configurations included] yes/no [Raw results and scripts included] yes/no
[Clean install tested] yes/no
```

## Reverify each cycle

- Whether the next call asks for artifacts or a checklist.
