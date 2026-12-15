---
name: alenex-related-work
description: Use when positioning an ALENEX paper: a clear comparison with related work early in the body, anonymous third-person self-citation, prior-result rules for earlier conference and journal versions, and baselines that reviewers can verify. Does not choose citations.
---

# ALENEX related work

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ALENEX26.

- The body must give "a clear comparison with related work" next to the problem statement and results summary.
- Previous results: "Results previously published or accepted for publication in the proceedings of another conference cannot be submitted." Simultaneous submission to a conference with published proceedings is not allowed. Workshops and conferences without formal proceedings are exempt. A result already accepted in a journal cannot be submitted; one under journal review can, with the status stated on the front page at the full-paper deadline.
- Self-citation in the third person for the double-blind process; drafts on arXiv and talks are allowed.

## Method

1. List the closest algorithms and implementations, with the code you compared against and its version.
2. For each, say what is different: problem variant, data structure, parallelism, memory model, or evaluation.
3. State where an earlier workshop or journal version exists and how this paper differs.
4. Keep the comparison factual; avoid naming your own earlier paper in the first person.

## Output

```text
[Closest baselines with versions] <list> [Journal-submitted status on front page] yes/no/n.a. [Third-person self-citations] yes/no
```

## Reverify each cycle

- The "Previous or Simultaneous Submissions" paragraph.
