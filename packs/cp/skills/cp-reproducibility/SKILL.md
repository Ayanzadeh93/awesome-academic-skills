---
name: cp-reproducibility
description: Use when making a CP result reproducible under double-blind review: anonymised code and data links, pinned solver and model versions, seeds, raw logs and a build recipe, with a persistent archive after acceptance. The 2026 call describes no artifact evaluation. Does not promise a badge.
---

# CP reproducibility

## What the call says

The 2026 call allows supplemental material, "for example, experimental results or code", to be referenced if this does not reveal the authors' identities, for example via https://anonymous.4open.science. It says the paper must stand without it and that reviewers decide whether to look. It describes no artifact-evaluation track, no badges and no reproducibility checklist. Read on 2026-12-14 from https://satlive.org/2026/01/20/cp26-cfp.html.

## For the submission

| Item | Practice |
|---|---|
| Anonymous link | An anonymised mirror of the repository |
| Contents | Models, instance generators or instances, scripts and raw logs |
| README | How to build, how to run, how to regenerate each table |
| Identity | Remove names from commit history, file headers, paths and logs |

Check by cloning the mirror into a fresh directory and searching for your names, institution and system name.

```bash
git clone <anonymous-mirror> check && cd check
grep -R -n -i -E 'Surname|University of X|your-lab|github.com/yourname' . || echo "no identifying string found"
```

## Pin everything

| Layer | Practice |
|---|---|
| Solver | Exact version or commit, and the build flags |
| Model | The model file for each problem, in the language used |
| Libraries | Version and checksum |
| Hardware | CPU, memory, operating system, threads |
| Seeds | Written in the logs |

## Separate raw from derived

Keep one line per run: instance, solver, parameters, seed, status, time, objective. Generate every table and plot from those lines by script.

## Check solutions

A checker that verifies feasibility and the objective value, independent of the solver, makes results trustworthy. Certification and testing appear among the 2026 primary keywords, so reviewers may value it. This is advice, not a requirement.

## After acceptance

Replace the anonymous link by a persistent archive with an identifier, and record the version used in the paper. The call does not require it. It helps readers.

## Output

```text
[Anonymous link works and holds code, models and logs] yes/no
[Identity search clean] yes/no [Versions and seeds pinned] yes/no
[Tables from raw logs by script] yes/no [Independent solution checker] yes/no/n.a.
```

## Reverify each cycle

- Whether the call adds a reproducibility checklist or an artifact track.
