---
name: dsn-supplementary
description: Use when deciding where extra material goes for a DSN paper: the page limit includes appendices, only references are excluded, the rebuttal accepts no images or links, and artifacts come after acceptance. Does not trim the paper.
---

# DSN supplementary material

## What the 2027 call states

- "The number of pages indicated above includes everything: title page, text, figures, appendices, etc. Only references are not included in the page limit. Papers that exceed the number of pages for that submission category will be rejected without review." The limits are 11 (regular), 7 (experience report), 7 (tool), 6 (Industry Track) and 4 plus references (Disrupt).
- "There is no page limit for references — however, authors must not put any text or figures on the pages for the references — if so, those pages will be included in the page limits."
- The rebuttal is "strictly limited to 750 words", and "any extra information, including images or links to additional material in the rebuttal, will be discarded".
- Artifacts (code, datasets) are submitted after acceptance to the artifact track, which does not feed back to the research PC.
- Revised versions allow one extra page, and may not include "more than 30% new content".

Read on 2026-12-15 from https://dsn2027-berlin.github.io/call-for-contributions/. The call describes no separate supplementary-material upload, so extra material outside the page limit is not available at submission. Do not assume it.

## Where each kind of content goes

| Content | Place |
|---|---|
| Proofs, extra experiments, parameter tables | Inside the page limit, as an appendix. It counts |
| Code and data | Artifact track after acceptance, archived on Zenodo or Figshare |
| Responses to reviewers | Rebuttal, 750 words, text only |
| Changes made in revision | The marked and described revised paper |

## Pitfalls

- An appendix that pushes the paper over the page limit. That is rejection without review.
- Text or figures on reference pages, which then count toward the limit.
- Links in the paper to a repository that identifies the authors. The submission is double-blind.

## Output

```text
[Total pages excluding refs] <n>/<11 or 7> [Reference pages hold only references] yes/no [Repository link anonymous] yes/no/n.a.
```

## Reverify each cycle

- The page-limit sentence and whether a separate supplement has been added.
