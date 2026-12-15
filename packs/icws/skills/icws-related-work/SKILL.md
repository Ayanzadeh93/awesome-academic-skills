---
name: icws-related-work
description: Use when writing related work for an ICWS submission under double-blind rules: names, affiliations and links removed, prior work in the third person or with blinded references, preprints allowed, and no simultaneous submission. Does not search the literature.
---

# ICWS related work

## What the 2026 pages state

- "All conferences affiliated with IEEE SERVICES implement a double-blind reviewing process. Author names and affiliations should not appear in the paper. The authors should make a reasonable effort not to reveal their names and affiliations in the text, figures, photos, links, or other data contained in the paper. Authors' prior work should be preferably referred to in the third person; if this is not feasible, the references should be blinded."
- Unpublished articles or technical reports on a non-profit preprint server such as arXiv can be submitted "after necessary changes are made to comply with the rules of IEEE SERVICES concerning authorship and anonymization".
- "Authors should not simultaneously submit the same unpublished paper to multiple conferences for review." IEEE may exclude papers "containing substantial previously published material with little new research contribution".
- Manuscripts violating the rules "will regretfully be desk rejected without review".

Read on 2026-12-15 from https://services.conferences.computer.org/2026/info-for-authors/.

## What to cover

| Item | Why |
|---|---|
| Prior service discovery, composition, QoS and security work for the same problem | Novelty is judged against it |
| Standards, protocols and platforms the work builds on | Defines the service model |
| Recent LLM and agent service work, if the paper is in an AI theme | The call frames the conference in the era of agentic AI |
| Datasets and benchmarks used by earlier papers | Comparisons need the same ones |
| Your earlier papers, third person | Reviewers need context |

## Pitfalls

- A related-work paragraph naming your lab or project.
- A blinded reference with no placeholder text. The call allows blinding only when the third person is not feasible.
- A preprint under the same title that names the authors, when the reviewers could find it. The call allows preprints, so the point is not to promote it during review.

## Output

```text
[Third-person citations] yes/no [Links and figures anonymous] yes/no [Duplicate-submission check] clear/<issue> [Service baselines compared] yes/no
```

## Reverify each cycle

- The anonymization paragraph and the preprint sentence.
