---
name: alenex-topic-selection
description: Use when deciding whether work fits ALENEX: the call wants design, implementation and experimental evaluation of algorithms and data structures, ideally bridging theory and practice, plus methodology papers on experimental standards. Reports fit against the topic list. Does not rank ideas.
---

# ALENEX topic selection

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ALENEX26 (the 2026 symposium call, Vancouver, 11 to 12 January 2026). The next edition's call wins.

"The aim of ALENEX is to provide a forum for the presentation of original research in the design, implementation, and experimental evaluation of algorithms and data structures. Typical submissions will include an extensive experimental analysis of nontrivial algorithmic results, ideally bridging the gap between theory and practice. We also invite submissions that address methodological issues and standards in the experimental evaluation of algorithms and data structures."

Listed topics: combinatorial optimization and mathematical programming; computational biology; data science and data management; application-inspired exact, approximation, randomized, streaming and learning-augmented algorithms; graph and hypergraph algorithms; string algorithms and data structures; computational geometry; algorithms on modern platforms (memory hierarchies, accelerators, novel memory); parallel and distributed computing; machine learning and statistical methods for combinatorial problems; other applications such as security, finance, chemistry, physics and quantum computing.

ALENEX is held jointly with SODA and SOSA; the call lists its own program committee and chairs.

## Fit test

| Question | Pass when |
|---|---|
| Is there an algorithm or data structure at the core? | Named and implemented |
| Is the evaluation experimental and nontrivial? | Real or realistic inputs, a real baseline |
| Does it bridge theory and practice? | A bound or idea tested, or a practical gap explained |
| Or is it a methodology paper? | It addresses standards for experiments |

A purely theoretical result without implementation is not what the call describes.

## Output

```text
[Core algorithm/data structure] <text> [Experimental evidence] yes/no [Closest topic] <text> [Methodology paper] yes/no
```

## Reverify each cycle

- The aim paragraph and the topic list.
