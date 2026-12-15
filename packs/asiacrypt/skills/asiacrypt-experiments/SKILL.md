---
name: asiacrypt-experiments
description: Use when reporting implementations, benchmarks, cryptanalysis or concrete-security numbers in an Asiacrypt paper: the platform, the code, how the figures were obtained and what the artifact process will later ask for. Does not run experiments.
---

# Asiacrypt experiments

## What the call says, and does not say

The 2026 paper-submission page sets no rule for how to report experiments. It says supplementary material may hold "program code, additional experimental data", and that papers are likely rejected if the committee cannot verify the results in the short review window. The artifact call, read on 2026-12-15 from https://asiacrypt.iacr.org/2026/artifacts.php, shows what it expects an implementation to come with, which is the right checklist for the paper too.

## What an artifact for an implementation contains

The artifact call lists, for software implementations (performance, formal verification and so on):

- the source code of the implementation;
- a list of all dependencies required, with versions;
- the test harness;
- instructions on how to build and run the software and the harness;
- a description of the platform on which the results in the paper were obtained;
- instructions or scripts to process the harness output into summary statistics.

For hardware implementations and physical attacks it lists a precise description of the equipment, the source of any software, dependencies, instructions to build and run the device or carry out the attack, and scripts to interpret the results.

## What to put in the paper

| Item | Where |
|---|---|
| Platform (CPU, compiler and flags, library versions, frequency policy) | Evaluation section or table caption |
| What is measured (cycles, time, size, rounds) and how many repetitions | Same |
| Baselines and where their numbers come from (re-run or quoted) | Comparison table |
| Parameters and the security level they target, with the estimator used for concrete security | Parameter table |
| For cryptanalysis: the attack model, the cost metric and the memory assumption | Analysis section |

## Pitfalls

- Mixing numbers from different machines in one table without saying so.
- Comparing a quoted figure against your freshly measured one.
- A security-level claim without the estimate or the script behind it.
- Giving a link to a repository that identifies the authors. Anonymize it, since the submission must be anonymous.

## Output

```text
[Platform stated] yes/no [Baselines re-run or quoted, marked] yes/no
[Parameters tied to a security estimate] yes/no [Repository link anonymous] yes/no/n.a.
```

## Reverify each cycle

- The artifact call's list of expected components and the paper-submission page's supplementary paragraph.
