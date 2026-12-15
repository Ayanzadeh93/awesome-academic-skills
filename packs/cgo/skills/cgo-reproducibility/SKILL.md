---
name: cgo-reproducibility
description: Use when making a CGO result reproducible: the benchmark repository for tool papers, pinned toolchains, a container for the artifact, the Artifact Appendix of up to two pages and archival deposit for the Artifacts Available badge. Does not promise a badge.
---

# CGO reproducibility

## What the call says

- Artifact evaluation is run by a separate committee that assesses how artifacts support the paper. It follows the ACM artifact reviewing and badging policy.
- An artifact can be software systems, scripts used to run experiments, input datasets, raw data collected in the experiment, or scripts used to analyse results.
- Packaging in "one stand-alone container or VM which provides all required dependencies", for example Docker, Singularity, VirtualBox or Vagrant, is strongly encouraged.
- Unusual hardware or proprietary software must be raised with the AE chairs before submission.
- For the Artifacts Available badge, a qualified archival repository is needed, for example Zenodo, figshare or Dryad. Personal web pages and GitHub repositories are not sufficient.

Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-artifact-evaluation and https://2027.cgo.org/track/cgo-2027-papers.

## One workflow

```bash
make build         # toolchain, dependencies, tool
make quick         # a few minutes, one benchmark, expected output
make results       # the paper's main experiments
make tables        # regenerate tables and plots from raw logs
```

The targets are suggestions.

## Pin everything

| Layer | Practice |
|---|---|
| Base | A container image with a fixed digest, or a VM image |
| Toolchain | Exact compiler, LLVM or GCC version, flags and build options |
| Benchmarks | Suite version and input sets, with licences |
| Hardware | The CPU or GPU used, and what a different machine will change |
| Randomness | Seeds in logs |

## Hardware dependence

Compiler papers often report performance on specific hardware. Provide a way to check functionality on commodity hardware, and say which numbers depend on the machine. The call says variation in empirical results is tolerated, since it is unavoidable in computer systems research.

## Raw data

Keep raw measurements and the scripts that turn them into tables. Evaluators validate claims, not only that the tool runs.

## For tool papers

Provide the benchmark repository, public availability and a web page with documentation, since these are selection criteria. The artifact must be functional.

## Output

```text
[Container or VM with all dependencies] yes/no [Quick test minutes] <n>
[Raw logs and table scripts] yes/no [Toolchain and benchmark versions pinned] yes/no
[Archive on Zenodo, figshare or Dryad] <id or none>
```

## Reverify each cycle

- The packaging advice and the badge definitions.
