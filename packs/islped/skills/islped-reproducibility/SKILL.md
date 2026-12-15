---
name: islped-reproducibility
description: Use when making an ISLPED paper reproducible: the 2026 call states no reproducibility or artifact requirement, so this skill lists what to document for circuits, EDA flows and accelerators and what the design contest requires. Does not invent a policy.
---

# ISLPED reproducibility

## What the 2026 pages state

The call for papers, read on 2026-12-15 from https://islped.org/2026/call-for-papers/, states no reproducibility checklist, no artifact evaluation and no code or data policy for papers. The design contest asks for proof of implementation and a live in-person demo (https://islped.org/2026/call-for-low-power-designs/). Do not assume more.

## What to document anyway

| Kind of work | Document |
|---|---|
| Circuit | Schematic or netlist parameters, process and corners, simulator and version, test conditions |
| Architecture or RTL | Configuration, library, synthesis and place-and-route settings, workload and activity files |
| EDA method | Tool versions, scripts, benchmark designs, seeds, runtime machine |
| AI accelerator | Models, quantization, batch size, dataset subset and how energy is measured |
| System or software | Platform, governor settings, measurement setup and sampling rate |

## Before submission

1. Keep scripts that regenerate each table and figure.
2. Record versions of every tool and library.
3. Decide what can be released after acceptance. Do not link identifying repositories in the anonymous submission.

## Output

```text
[Regeneration scripts] yes/no [Tool versions recorded] yes/no [Release decision] yes/no [Anonymous submission links] none/<issue>
```

## Reverify each cycle

- Whether the next call adds a reproducibility or artifact requirement.
