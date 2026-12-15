---
name: tacas-reproducibility
description: Use when making a TACAS result reproducible: the mandatory data availability statement, a pinned environment, version-pinned dependencies, a representative subset that runs in about 8 hours on a notebook, and the evidence an artifact evaluator will look for. Does not guarantee a badge.
---

# TACAS reproducibility

## The two places the call asks for it

1. Every ETAPS conference paper needs a data availability statement, placed just before the references, not counted in the page limit.
2. TACAS runs artifact evaluation. For regular tool and demonstration papers it is mandatory, and for research and case-study papers it is optional after acceptance.

The artifact criteria on the TACAS AE page are: consistency with and replicability of the paper's results, completeness, documentation and ease of use, and availability in a permanent online repository. Read on 2026-12-14 from https://etaps.org/2027/conferences/ae-tacas/.

## One command each

The AE page says that ideally there is a single command to build the tool and a single command to run the experiments. Make that the target.

```bash
make build        # builds everything, installs pinned dependencies
make smoke        # a few minutes, checks the tool runs and gives one known answer
make subset       # representative subset, within about 8 hours on a modern notebook
make full         # the complete experiments
make tables       # regenerates the tables and plots of the paper from raw logs
```

The names are a suggestion. The "about 8 hours on a modern notebook" figure and the advice to include the full set for those with more hardware come from the AE page.

## Pin everything

| Layer | Practice |
|---|---|
| Base | The TACAS VM or a Docker image with a fixed digest |
| Dependencies | Exact versions and checksums. The call says external resources are used at your own risk and should be version pinned |
| Tool | A tag or commit that matches the paper |
| Data | Benchmarks copied into the archive, with licences |
| Randomness | Seeds written to the logs |

## Separate raw data from tables

Keep the raw outputs of every run in the archive, and script the step from raw outputs to tables. A reader can then check a table cell without rerunning the experiment.

## Test like the reviewer

The AE page says reviewers likely use a machine different from yours and suggests testing on other platforms and architectures. The 2027 VM exists in amd64 and arm64 versions. Test on a clean machine, and write down the platforms you tested.

## Exemptions

Tool and demonstration papers may be exempted from the artifact, the VM or both badges for reasons such as special hardware, extreme resource requirements or licensing. Contact the AEC chairs as soon as you foresee it. Provide the most complete artifact you can.

## Output

```text
[Data availability statement drafted with DOIs] yes/no
[Single build command] yes/no [Single run command] yes/no
[Smoke test minutes] <n> [Representative subset hours] <n>
[Raw logs and table scripts included] yes/no [Platforms tested] <list>
[Dependencies pinned] yes/no
```

## Reverify each cycle

- The AE page's environment, VM version and subset-time advice.
