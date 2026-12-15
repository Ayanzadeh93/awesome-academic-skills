---
name: usenix-atc-experiments
description: Use when designing and reporting USENIX ATC evaluations: sound experimental and statistical methods, no misleading benchmarks, disclosure of what is implemented, workloads and traces, and ethics and vulnerability disclosure for experiments with users or data. Does not run experiments.
---

# USENIX ATC experiments

## What the instructions state

Read on 2026-12-15 from https://www.usenix.org/conference/atc25/submission-instructions and the call for papers (2025 cycle).

- The paper should "demonstrate the pros and cons of the latter using sound experimental and statistical evaluation methods". "Submissions must not use misleading benchmarks."
- The call stresses "implementations and experimental results" and values released traces, data, code and tools.
- Ethics: authors attest that the work follows their institution's ethical standards; experiments with users or user data (network traffic, passwords, social media) follow beneficence, minimal risk, voluntary consent, respect for privacy and limited deception; the PC may examine ethical soundness.
- Vulnerabilities: describe the steps already taken or planned to address them, for example disclosure to vendors. The same applies to PII and sensitive data.
- The calls give no specific hardware or statistics rule.

## Report this (advice)

| Item | Detail |
|---|---|
| Testbed | Hardware, OS, kernel, versions, configuration |
| Workloads | Source, size, representativeness, why not misleading |
| Baselines | State-of-the-art systems, tuned fairly |
| Metrics | Throughput, latency percentiles, resource use, with repeats |
| Statistics | Repeat count, spread, confidence intervals |
| Ablations | The contribution of each design element |
| Negative results | Workloads where the system loses |

## Output

```text
[Workloads justified] yes/no [Baselines tuned] yes/no [Repeats and spread] yes/no [Ethics/vulnerability statement] yes/no/n.a.
```

## Reverify each cycle

- The ethics, benchmark and process paragraphs.
