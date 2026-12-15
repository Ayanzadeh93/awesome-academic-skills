---
name: cgo-topic-selection
description: Use when deciding whether a result fits CGO 2027 and which of its three paper types, standard research, tool or practical experience, to submit, with the title prefixes and the artifact obligation of each. Does not judge whether the idea is good.
---

# CGO topic selection

## What CGO is for

The 2027 call describes CGO as the premier venue for researchers and practitioners at the interface of hardware and software, covering optimization and code generation from purely static to fully dynamic approaches, and from software-only methods to architectural support. CGO 2027 is in Salt Lake City, 20 to 24 March 2027, co-located with HPCA, PPoPP and CC. Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

## Scope check

The call lists these among its topics.

- Code generation, translation, transformation and optimization for performance, energy, virtualization, portability, security or reliability, and architectural support.
- Optimization and code generation for emerging programming models, platforms and domain-specific languages.
- Machine-learning-based code generation, analysis, transformation and optimization.
- Compiler abstractions and intermediate representations, and vertical integration of language features, optimizations and runtime support for parallelism.
- Deployed static or dynamic compiler and runtime systems for general-purpose, embedded, cloud or HPC platforms.
- Parallelism, heterogeneity, reconfigurable architectures, and targets such as TPUs, GPUs, SoCs, CGRAs and quantum computers.
- Compiler support for vectorization, thread extraction, task scheduling, speculation, transactions, memory management, data distribution and synchronization.
- Novel and efficient tools.

## Three paper types

All use the ACM format and have up to 11 pages, references excluded.

| Type | Title prefix | What the call asks | Artifact |
|---|---|---|---|
| Standard research | none | Original contribution in the CGO area | Optional for accepted papers. The committee may conditionally accept subject to passing AE |
| Tool | `Tool:` | A new tool's functionality: the problem, how it works, an evaluation. It need not be novel research, but must solve a novel problem or solve it in a novel and better way | Mandatory. Successful evaluation is required for final acceptance |
| Practical experience | `Practical:` | A practical experience with realistic case studies, with the source of novelty made clear and conclusions that apply beyond the evaluated system | Encouraged, not required. The committee may accept conditionally subject to passing AE |

The prefixes can be removed in the camera-ready.

## Selection criteria for the special types

- Tool: originality (CGO technologies applied to real-world problems), usability (broad applicability), documentation (a web site), availability (public use), a benchmark repository, foundations (a summary is enough), and a functional artifact that supports the paper's claims.
- Practical experience: originality (known techniques applied to a new system, or scaled to significantly larger settings), insight (meaningful, unexpected or novel conclusions), and applicability beyond the specific system.

## Decision rules

- New technique with evaluation: standard.
- Software that others will use, with documentation and benchmarks: tool.
- Lessons from applying or scaling techniques in a real system: practical.

## Output

```text
[Type and title prefix] standard / Tool: / Practical: [Scope topic] <topic>
[Artifact obligation] mandatory / optional / encouraged [Round planned] R1 / R2
```

## Reverify each cycle

- Types, criteria, prefixes and the two-round model on the live call.
