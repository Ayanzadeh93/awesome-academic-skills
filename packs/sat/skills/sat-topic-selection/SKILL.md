---
name: sat-topic-selection
description: Use when deciding whether a result fits SAT and which of its three categories, long, short or tool paper, to choose, including the out-of-scope rule for papers claiming to settle a major open question. Based on the 2026 call. Does not judge whether the idea is good.
---

# SAT topic selection

## What SAT is for

The 2026 call describes SAT as the premier annual meeting for the theory and applications of propositional satisfiability, "broadly construed". That includes Boolean optimization such as MaxSAT and pseudo-Boolean constraints, QBF, SMT, model counting, and constraint programming for problems with clear connections to Boolean-level reasoning. SAT 2026 was held 20 to 23 July 2026 in Lisbon as part of FLoC 2026. These are the 2026 rules, read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp. The live call for the next edition wins.

## Scope check

The call lists these topics, among others.

- Theoretical advances: algorithms, proof complexity, parameterized complexity and other complexity issues.
- Practical search algorithms, knowledge compilation.
- Implementation-level details of SAT solving tools and SAT-based systems.
- Problem encodings and reformulations.
- Applications, both new domains and improvements to existing approaches.
- Case studies and reports on insightful findings based on rigorous experimentation.

## Out of scope

Papers claiming to resolve a major long-standing open question in mathematics or computer science, for example one with a Millennium Prize, are outside the scope, because the schedule gives insufficient time to referee them. The call tells authors to send such papers to a technical journal.

## Choose the category

| Category | Length, excluding references and appendices | What the call expects |
|---|---|---|
| Long | 9 to 15 pages | Original research with detail to assess merits and relevance |
| Short | Up to 8 pages | The same quality standards and a similar contribution per page |
| Tool | Up to 8 pages | Design and implementation of a tool and its novel features, with a publicly available artifact and a usage description or manual |

The classification affects the length of the presentation. The PC does not reclassify submissions, and it is the author's responsibility to make the paper self-contained within the chosen limit. Reviewers are not required to read appendices.

## Decision rules

- Choose long when the contribution needs more than 8 pages to be complete.
- Choose short when the contribution is complete in 8 pages, and do not pad.
- Choose tool when the novelty is the tool and its features. A previously presented tool needs significant, clear enhancements.
- Applications and case studies are welcome and are not expected to introduce novel solving methods, but must describe weaknesses and strengths in sufficient depth.

## Output

```text
[Category] long / short / tool [Scope topic] <topic>
[Out-of-scope rule triggered] no / yes (send to a journal)
[Self-contained within the limit] yes/no [Artifact plan for a tool paper] <link or plan>
```

## Reverify each cycle

- Categories, limits and the out-of-scope rule on the live call.
