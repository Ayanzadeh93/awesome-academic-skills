---
name: tacas-topic-selection
description: Use when deciding whether a result belongs at TACAS 2027 and in which of its four submission categories: research, case study, regular tool or tool demonstration. Maps the claim to the category's stated obligations and its artifact rule. Does not judge whether the idea is good.
---

# TACAS topic selection

## What TACAS is for

The 2027 TACAS page describes a forum for "rigorously based tools and algorithms for the construction and analysis of systems", and says theoretical papers with clear relevance for tool construction and analysis, tool descriptions, and case studies with a conceptual message are all encouraged. TACAS 2027 is the 33rd edition and part of ETAPS 2027 in Copenhagen (main conferences 12-15 April 2027). Read on 2026-12-14 from https://etaps.org/2027/conferences/tacas/ and https://www.etaps.org/2027/cfp.

## Scope check

The page lists these topics, among others. Tick the ones your paper actually engages.

- Specification and verification techniques, software and hardware verification.
- Analytical techniques for real-time, hybrid or stochastic systems, and for safety, security or dependability.
- SAT and SMT solving, theorem proving, model checking.
- Static and dynamic program analysis, testing, abstraction techniques.
- Compositional and refinement-based methodologies, system construction and transformation.
- Machine-learning techniques for synthesis and verification.
- Tool environments and tool architectures, applications and case studies.

If none applies, the paper is probably out of scope. The list is "not limited to", so a borderline topic needs a sentence that ties it to building or analysing systems with rigorous methods.

## Choose the category

| Category | The call's obligation | Length | Artifact |
|---|---|---|---|
| Research | A principled advance to theoretical foundations, with experimental validation where applicable | 18 pages plus optional appendix | Optional, after acceptance |
| Case study | Full-length application of community techniques to a problem of practical importance, with modelling discussed and a conclusion of interest beyond TACAS | 18 pages plus optional appendix | Optional, after acceptance |
| Regular tool | A tool of broad interest or a new version built on novel techniques, with benchmarking against other tools and earlier versions | 18 pages plus optional appendix | Mandatory, submitted shortly after the paper |
| Tool demonstration | A short paper on the tool, its usage and why it is interesting; no new features, algorithmic background or thorough evaluation required | 6 pages plus optional appendix | Mandatory |

Page limits exclude the bibliography. Each author may submit at most 5 papers.

## Decision rules

- If the novelty is an algorithm or theorem, choose research and plan an evaluation.
- If the novelty is a tool whose users could install it, choose regular tool, and accept that the artifact is part of the review.
- If the novelty is a conceptual lesson from applying known techniques to a real problem, choose case study.
- If the tool is useful but the techniques are not new, choose tool demonstration.

## Cost of each choice

Tool and demonstration papers must pass artifact evaluation, and the AE page says the artifact is expected to satisfy the Functional and Available badges. The result is considered in paper review and rebuttal. Research papers are double-blind, so their review does not see your names. The call limits double-blind review to regular research papers for TACAS.

## Output

```text
[Category] research / case study / regular tool / tool demo
[Scope topics ticked] <list> [Why this category] <one sentence>
[Artifact obligation] mandatory by 29 Oct 2026 / optional after acceptance
[Papers per author within 5] yes/no
```

## Reverify each cycle

- The category definitions, page limits, the per-author cap and the artifact obligations, all on the live TACAS and ETAPS call pages.
