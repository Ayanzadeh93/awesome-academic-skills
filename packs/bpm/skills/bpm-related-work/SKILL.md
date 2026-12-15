---
name: bpm-related-work
description: Use when writing or auditing related work for a BPM paper across three tracks and three communities, process mining and modelling, information systems and management research, and formal methods. Positions against the state of the art as the call requires. Does not claim a complete survey.
---

# BPM related work

## What the call requires

Each track asks for positioning. Foundations papers need a clear description of the problem and positioning concerning the state of the art. Engineering papers need a significant contribution beyond existing artifacts, and AI-based artifacts must justify their adaptation to the BPM context. Management papers need positioning against the state of the art. Submissions should cite all relevant published literature. Read on 2026-12-14 from https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/.

## Map by track

| Track | Neighbourhood to cover |
|---|---|
| I | Formal models of processes, verification and analysis, process algebras, Petri nets, object-centric and data-aware models, complexity and algorithms |
| II | Process discovery, conformance checking, predictive and prescriptive monitoring, simulation, process automation, tools and benchmarks |
| III | Process management capabilities, governance, BPM adoption and maturity, organisational routines, socio-technical research, design science |

Draw from the neighbouring communities when the paper touches them. Process mining, conceptual modelling and information systems research have different citation habits.

## Comparison table

| Field | Content |
|---|---|
| Work and year | The nearest approach |
| Problem | The same, a subset or a superset |
| Method | Technique or research method |
| Evidence | Evaluation or study type |
| Gap or difference | One honest line |

For Track II, include the available tool or implementation and say whether you compared with it. For Track III, include the theory or the framework you extend.

## AI-based artifacts

The Engineering track says an AI-based contribution cannot be a mere application of existing techniques. Cite the AI technique's own literature and say what had to change for BPM data, such as event logs, process models or business rules.

## Self-citation

Third person, and a blinded reference if needed. Keep the reference list complete.

## Check novelty

Search the last three years of BPM proceedings, process mining and information systems journals. Check each phrase in the title in case another community calls the idea by another name.

## Output

```text
[Track] <track> [Nearest approaches compared] <n>
[Neighbouring communities cited] <list> [AI adaptation justified] yes/no/n.a.
[Self-citations in third person] yes/no
```

## Reverify each cycle

- The positioning requirement of each track on the live call.
