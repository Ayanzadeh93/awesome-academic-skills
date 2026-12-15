---
name: usenix-atc-topic-selection
description: Use when deciding whether work fits USENIX ATC: practical computer systems with implementations and experimental results, full versus short papers, the deployed systems track and the value placed on artifacts. Reports fit and track. Does not rank ideas.
---

# USENIX ATC topic and track selection

## What the call states

Read on 2026-12-15 from https://www.usenix.org/conference/atc25/call-for-papers and https://www.usenix.org/conference/atc25/submission-instructions (the 2025 call; the 2026 call page returned "Page not found"). The live call wins.

- "Seeks original, high-quality submissions that improve and further the knowledge of computing systems, with an emphasis on implementations and experimental results. We are interested in systems of all scales, from small embedded mobile devices to data centers and clouds."
- Scope: operating systems; runtime systems; parallel and distributed systems; storage; networking; security and privacy; virtualization; software-hardware interactions; performance evaluation and workload characterization; reliability, availability and scalability; energy and power management; bug-finding, tracing, analyzing and troubleshooting.
- "We value submissions more highly if they are accompanied by clearly defined artifacts not previously available, including traces, original data, source code, or tools."
- Judged on "relevance, novelty, technical merit, correctness, and clarity".

## Pick the type and track

| You have | Choose | Rule |
|---|---|---|
| A complete, evaluated system idea | Full paper | At most 12 pages |
| A complete idea that needs less space | Short paper | At most 6 pages; a complete idea, not a workshop-style position paper |
| Experience from a real deployment that need not be new | Deployed systems track | Limited double-blind; cannot switch tracks after submission |

## Fit test

1. State the system, the problem and the measured gain in two sentences.
2. Check that an implementation exists and the evaluation uses real workloads.
3. List the artifacts you can release (code, traces, data).

## Output

```text
[System and problem] <text> [Measured gain] <text> [Type] full/short/deployed [Artifacts releasable] <list>
```

## Reverify each cycle

- The overview, the type and track paragraphs and the scope list.
