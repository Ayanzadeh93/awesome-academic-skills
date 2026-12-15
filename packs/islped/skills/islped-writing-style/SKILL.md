---
name: islped-writing-style
description: Use when writing an ISLPED paper: a 6-page double-column ACM paper plus one page of references, a power or energy claim backed by measurement or credible modeling, and a framing suited to circuits, architecture, EDA or systems reviewers. Does not rewrite the paper.
---

# ISLPED writing style

## What the 2026 call states

"Length: Up to 6 pages, double-column, plus 1 additional page for references only. Format: ACM Conference proceedings template, US Letter size. Review: Double-blind — submissions must be anonymous." The call states the topics but gives no section structure. Read on 2026-12-15 from https://islped.org/2026/call-for-papers/. The structure below is advice.

## Structure that serves a low-power paper

| Part | Make visible |
|---|---|
| Problem | The power, energy or thermal bottleneck and its size, with a number |
| Idea | The technique at circuit, architecture, tool or system level, in one figure |
| Method | Enough detail to repeat the design or the model |
| Evaluation | Power, energy, delay, area or accuracy, against the state of the art at the same operating point |
| Overheads | Area, timing, complexity or accuracy cost of the saving |
| Limits | Process, voltage, workload or scale where it stops working |

## Checks before you submit

- State the headline number in the abstract: the percent saving, the energy per operation or the efficiency, with its baseline.
- Give operating conditions: technology node, supply voltage, frequency, temperature, workload.
- Say whether numbers are from silicon, post-layout, RTL simulation or a model.
- For an Industrial Design Track paper, emphasize the industrial-scale design, the challenges met and the lessons learnt.
- Fit the 6 pages. The extra page holds references only.

## Output

```text
[Headline number with baseline in the abstract] yes/no [Operating conditions stated] yes/no [Source of numbers stated] silicon/post-layout/RTL/model
[Overheads reported] yes/no [Pages] <n>/6 plus references
```

## Reverify each cycle

- The page limit sentence and the format line.
