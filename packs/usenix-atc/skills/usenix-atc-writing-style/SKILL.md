---
name: usenix-atc-writing-style
description: Use when drafting a USENIX ATC paper: the structure of a good submission, an abstract and introduction focused on the difference from what exists, no over-claiming, disclosure of what is and is not implemented, and the generative-AI attestation. Does not write the text.
---

# USENIX ATC writing style

## What the instructions state

Read on 2026-12-15 from https://www.usenix.org/conference/atc25/submission-instructions (2025 cycle).

"A good submission will typically: motivate a significant problem; propose a practical solution or approach that makes sense; demonstrate the pros and cons of the latter using sound experimental and statistical evaluation methods; disclose what has and has not been implemented; articulate the new contributions beyond previous work; and refrain from over-claiming, focusing the abstract and introduction sections primarily on the difference between the new proposal and what is already available."

- Judged on relevance, novelty, technical merit, correctness and clarity; "an idea or a design that the PC deems flawed can be grounds for rejection".
- "Submissions must not use misleading benchmarks."
- Cite your own studies as if by a third party; do not write "reference removed for blind review".
- Generative AI: authors "must not submit papers containing sections generated entirely by generative AI" (text, graphs, experiments) and attest to this in HotCRP.

## Structure (advice)

| Section | Aim |
|---|---|
| Abstract and introduction | The problem, the gap against current systems, the result |
| Design | The key decision and its alternatives |
| Implementation | What was built, in what size, on what base |
| Evaluation | Workloads, baselines, statistics, ablations |
| Discussion | Limits and what is not implemented |

## Output

```text
[Difference from existing stated in abstract] yes/no [Not-implemented parts disclosed] yes/no [No over-claiming] yes/no [AI attestation ready] yes/no
```

## Reverify each cycle

- The "Process Overview" and generative-AI paragraphs.
