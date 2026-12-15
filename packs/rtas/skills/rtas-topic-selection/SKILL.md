---
name: rtas-topic-selection
description: Use when deciding whether a result fits RTAS, the IEEE Real-Time and Embedded Technology and Applications Symposium, which of its two tracks to choose and whether the timing properties are explicit enough. Based on the 2027 call. Does not judge the result.
---

# RTAS topic selection

## What RTAS is for

The 2027 call says RTAS is "a premier, top-tier conference focusing on systems with timing requirements". It welcomes work from distributed systems, cloud and edge computing, architecture, systems software, security and AI "wherever predictability, latency bounds, and timing guarantees are core design objectives". The 33rd RTAS is part of CPS-IoT Week, in Boulder, Colorado, 17 to 20 May 2027. Read on 2026-12-15 from https://2027.rtas.org/cfp/ and https://2027.rtas.org/submission/. The live call for the next edition wins.

## The scope gate

To be in scope a paper "must explicitly consider at least one" of two properties.

| Property | What the call says |
|---|---|
| Timing requirements | Broadly defined: hard, soft, probabilistic, QoS, throughput or latency. Authors "should specifically state the types of timing-related properties addressed" |
| Innovations supporting fundamental properties | Work that supports design, implementation, verification, validation or evaluation of predictable, dependable or efficient systems with timing requirements. Authors "should specifically state how their work can be used or built upon" |

Examples from the call. In scope: verification and test generation for an operating system to achieve timing or isolation guarantees, and a compiler that reduces worst-case execution time or provides sound timing distributions. Out of scope: work that "makes a system run faster on average", and test generation for functional correctness of embedded systems that gives no explicit improvement for timing.

## Which track

| Track | Devoted to | Topics the call lists |
|---|---|---|
| 1. Systems and Applications | Empirical research on system- or component-level analysis, optimization, verification, applications, runtime software and hardware | Applications; software stacks; hardware architectures; networking; distributed infrastructures; real-time AI and ML; tools and analysis |
| 2. Applied Methodologies and Foundations | Fundamental models and analysis techniques | Modeling; resource management; optimization; verification and validation |

RTAS welcomes papers with formal proofs and papers with only empirical validation of timing, with results from fundamental research, applied research and industry practice.

## Decision rules

- Choose Track 1 if the contribution is a system, implementation, deployment or empirical study. Empirical survey research on real-time systems is also welcome there.
- Choose Track 2 if the contribution is a model, analysis technique, scheduling method or verification method.
- If the paper's main gain is average speed, state which timing guarantee or bound it provides, or it is out of scope.

## Output

```text
[Timing property named] <type> [Track] 1 / 2 [In-scope example matched] yes/no
[How the work advances systems with timing requirements stated] yes/no
```

## Reverify each cycle

- The scope paragraph, the two tracks and their submission requirements on the next call.
