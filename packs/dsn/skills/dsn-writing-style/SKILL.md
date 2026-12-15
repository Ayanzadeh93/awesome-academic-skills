---
name: dsn-writing-style
description: Use when writing or revising a DSN paper: a first page that carries the title, paper type and a 150-word abstract, a clear novel contribution, practical applicability and validity, and the criteria the committee uses. Does not rewrite the paper.
---

# DSN writing style

## What the 2027 call states

Submissions "will be judged on insight, originality, significance, correctness, and potential impact". The conference "favors innovative and insightful research that explores new territory, continues a significant research dialogue, or reflects on experience with (or measurements of) state-of-the-art systems". Read on 2026-12-15 from https://dsn2027-berlin.github.io/call-for-contributions/.

Per category, the call says:

- Regular papers "should clearly describe a novel scientific contribution and a significant advancement of the state of knowledge in DSN-relevant topics" and "should address a significant problem with a compelling solution whose validity and practical applicability are clearly discussed".
- Practical experience reports should "show new insights and experiences informing the research and practice of robust computing system design".
- Tool papers should "describe and demonstrate the value that the tool brings to the dependability community".

## First-page rules

- The first page "must include the title of the paper, the type of the paper (Regular / Practical Experience / Tool), and a maximum 150-word abstract".
- The abstract is used by reviewers to bid: "describe the paper goals clearly, as well as the means used to achieve them".
- The first page is part of the paper and has technical material in it. It counts toward the page budget.
- Use of color is encouraged, but the paper should be readable in grayscale, and symbols and labels in graphs readable as printed.

## Structure that serves the criteria

| Criterion | Where the paper shows it |
|---|---|
| Insight | A stated lesson or finding, not only a result |
| Originality | The gap and how the work differs from the closest prior work |
| Significance | The fault or attack model and why it matters in practice |
| Correctness | Method, assumptions and evidence a reviewer can check |
| Potential impact | Who can use it and what it changes |

## Pitfalls

- Treating a threat model as an afterthought. Dependability and security papers are judged on the assumed faults or attacker.
- Unreadable figures once printed.
- A first page that is only a title block. The page counts, so use it.

## Output

```text
[First page: title, type, abstract <=150 words] yes/no [Fault or attack model stated] yes/no
[Grayscale-readable figures] yes/no [Insight stated in one sentence] yes/no
```

## Reverify each cycle

- The first-page rules and the category descriptions on the next call.
