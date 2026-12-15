---
name: icdt-related-work
description: Use when positioning an ICDT paper: results must be unpublished and not under submission elsewhere, own prior work is cited like anyone else's, anonymized citations are allowed for privileged systems, and preprints are allowed but not labelled. Does not choose citations.
---

# ICDT related work

## What the call states

Read on 2026-12-15 from https://edbticdt2027.github.io/contents/ICDT_CFP.html.

- Regular papers: "The results must be unpublished and not submitted for publication elsewhere, including the proceedings of other symposia or workshops."
- Anonymous submission: "References to the authors' own prior work must not be distinguished from other references. Where this is not possible (for instance, when referring to a specific system to which the authors have privileged access), anonymized citations are permissible."
- Preprints: "the authors may make their submissions available to the community via pre-print services such as ArXiv and through talks. We do require that work is not labeled as 'under submission at ICDT' or indicate that it is under review".
- Database Theory in Action papers "can be based on a previously published paper at another venue" and "should also include clear pointers to all relevant previous publications, websites, tools, repositories, etc."
- The call links the dblp index of ICDT to see previous editions.

## Method (advice)

1. Group prior results by problem and by technique (query class, data model, complexity measure).
2. For each close result, state the model, the bound and what yours improves, extends or separates.
3. Cite your own earlier papers in the third person ("Smith et al. showed"), never "our previous work".
4. For a Database Theory in Action paper, list the earlier venue and what is new here.

## Output

```text
[Closest known results and difference] <list> [Own work cited in third person] yes/no [Unpublished and not under submission elsewhere] yes/no
```

## Reverify each cycle

- The originality sentence and the anonymity paragraph.
