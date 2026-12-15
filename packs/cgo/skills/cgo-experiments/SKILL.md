---
name: cgo-experiments
description: Use when designing or auditing the evaluation of a CGO paper: benchmarks, baselines with flags, hardware, repeated measurements, compile-time cost, and the tool-paper requirements for a benchmark repository and functional artifact. Does not run experiments.
---

# CGO experiments

## What the call says

Tool papers must provide an evaluation of the tool, and the selection criteria include a benchmark repository ("a suite of benchmarks for testing should be provided"), public availability and a functional artifact that supports the claims. Practical experience papers must draw meaningful conclusions applicable beyond the evaluated system. Papers must be self-contained within 11 pages, so the headline evaluation belongs in the body. Supplementary material may include additional experimental results and datasets, which reviewers are not required to examine. Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

## Plan the evaluation

```text
RQ1 What speedup, energy saving or code-size change does the technique give over <baseline>?
RQ2 On which programs does it help or hurt, and why?
RQ3 What does it cost at compile time and in memory?
RQ4 Does it generalise across platforms and inputs?
```

## Protocol checklist

| Item | Record |
|---|---|
| Benchmarks | Suite, version, inputs, selection rule, exclusions with reasons |
| Baselines | Compiler and version, flags, why the strongest configuration is used |
| Platforms | CPU or GPU model, cores, frequency policy, memory, operating system, compiler toolchain |
| Method | Warm-up, number of runs, how time is measured, how noise is handled |
| Statistics | Geometric mean with spread, confidence intervals or the full distribution |
| Overheads | Compile time, binary size, memory, profile or tuning time |
| Correctness | How outputs were verified against the baseline |

## Report

- Per-benchmark results next to the geometric mean, so that regressions are visible.
- Variability across runs and machines.
- Compile-time cost, which is part of the trade-off.
- Cases where the technique does nothing or hurts, with a reason.

## Fair comparison

Give the baseline the best reasonable flags and the same inputs. Pin the machine's frequency settings or report them. Avoid comparing a new technique on a new machine with an old number from a paper.

## For tool papers

Provide the benchmark suite in the repository, show the tool on case studies, and report what improves once the tool is used. Make the evaluation part of the artifact, since evaluation is mandatory.

## Threats

State threats to validity: benchmark representativeness, hardware dependence, tuning only of your method, noise.

## Output

```text
[RQs] <n> [Benchmark suite with source and rule] yes/no [Baseline flags stated] yes/no
[Hardware and settings stated] yes/no [Runs and variability reported] yes/no
[Compile-time cost reported] yes/no [Regressions shown] yes/no
```

## Reverify each cycle

- The tool and practical selection criteria.
