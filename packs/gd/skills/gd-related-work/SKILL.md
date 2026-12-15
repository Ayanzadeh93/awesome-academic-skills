---
name: gd-related-work
description: Use when writing related work for a GD paper: positioning against drawing algorithms, bounds and visualization studies, naming all authors rather than et al., third-person self-citation, and prior publication limits. Based on the 2026 call. Does not search the literature.
---

# GD related work

## What the call states

- Long and short papers must report original research. "Results that have been previously published (or are scheduled for publication) in another conference proceedings or journal, as well as simultaneous submissions ... to other conferences with published proceedings or journals are not permitted, except for poster submissions."
- Papers are lightweight double-blind, so references to the authors' own related work are allowed "as long as the supporting text maintains anonymity (e.g., using sentences in the third person)".
- Avoid "et al." in citations. Name all authors for references with few authors.

Read on 2026-12-15 from https://graphdrawing.github.io/gd2026/pages/cfp.

## Positioning in graph drawing

Place the result against prior work on four axes.

| Axis | State |
|---|---|
| Graph class | The class the previous result covers and the class yours covers |
| Drawing convention | Straight-line, orthogonal, planar, layered, force-directed, and so on |
| Quality measure | Area, crossings, bends, angular resolution, stress, readability metric or user performance |
| Bound or finding | Upper or lower bound, complexity class, or a measured effect |

A table with these columns is clearer than prose. For Track 2, add the data, the tools and the user populations compared. This is advice, not a call requirement.

## Prior versions and posters

A poster may present "late-breaking research results (which may also appear elsewhere)". A long or short paper may not. If the result had a poster or a workshop version, say in the paper what is new.

## Self-citation

- Cite your earlier paper normally and describe it as "The authors of [#] show ...".
- Do not remove a reference the reader needs.
- An arXiv posting is consistent with the lightweight double-blind rule, which lets authors disseminate drafts. Do not cite it as independent evidence.

## Reference hygiene

```bash
pdftotext paper.pdf - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext paper.pdf - | grep -n 'et al' && echo "LOOK: et al. in the text"
```

Check each reference against its source. Include the generative-AI declaration if a tool helped with references.

## Output

```text
[Graph class, convention, measure and bound stated for closest work] yes/no
[et al. avoided] yes/no [Third-person self-references] yes/no [Prior versions disclosed] yes/no/n.a.
```

## Reverify each cycle

- The prior-publication rule, the anonymity text and the citation guidance.
