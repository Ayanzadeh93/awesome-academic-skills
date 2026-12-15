---
name: iswc-related-work
description: Use when positioning an ISWC paper: grounding in the literature is a review criterion, own work is cited in third person, and the prior-publication rule bars work under review, published or accepted elsewhere, with workshop papers allowed if rights remain. These are the 2024 rules. Does not choose citations.
---

# ISWC related work

## What the call states

Read on 2026-12-15 from the ISWC 2024 Call for Research Track Papers (https://iswc.umbc.edu/call-for-research-track-papers/), the latest full call that could be read. These are the 2024 rules. The ISWC 2026 call pages (https://iswc2026.semanticweb.org/#/calls) are a JavaScript shell that could not be read; the only 2026 facts used here come from the ISWC 2026 publicity post (https://mailman.zih.tu-dresden.de/groups/public/dl/2026/006883.html). The live call wins.

- Review criteria include "Originality & novelty" and "Grounding in the literature".
- "The references should include all published literature relevant to the paper. When referring to one's own work, use the third person, rather than the first person. For example, say 'Previously, Foo [4] showed that...,' rather than 'In our previous work [4] we showed that...'"
- "ISWC 2024 will not accept research papers that, at the time of submission, are under review for or have already been published in, or accepted for publication, in a journal or another conference. Prior submissions to workshops are fine as long as the authors still hold sufficient rights to publish overlapping content in the proceedings. The conference organizers may share information on submissions with other venues to ensure that this rule is not violated."
- "Each submission must be original. Authors need to authorize the organizer to perform a plagiarism check of the paper."

## Method (advice)

1. Group prior work by task (ontology engineering, knowledge graph construction, reasoning, querying, applications).
2. For each close paper, state the data, the method and the result, then the difference.
3. Say how each related result applies in a Semantic Web setting.

## Output

```text
[Closest prior work and difference] <list> [Own work in third person] yes/no [Not under review or published elsewhere] yes/no
```

## Reverify each cycle

- The prior-publication paragraph.
