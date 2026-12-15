---
name: icdt-supplementary
description: Use when deciding what goes beyond the ICDT page limit: one clearly marked appendix read at the committee's discretion, no online appendices, and no other supplement channel in the call. Says where each kind of content goes. Does not trim the paper.
---

# ICDT supplementary material

## What the call states

Read on 2026-12-15 from https://edbticdt2027.github.io/contents/ICDT_CFP.html.

- Regular papers are "at most 15 pages, excluding references. Additional details may be included in a clearly marked appendix, which, however, will be read at the discretion of the program committee (online appendices are not allowed)."
- "Papers not conforming to these requirements may be rejected without further consideration."
- The text read mentions no separate supplementary file, data upload or video.
- DTiA papers are 4 pages plus references; the call gives no appendix rule for them.

## Where content goes

| Content | Place |
|---|---|
| Statements, proof ideas, intuition | The 15 pages |
| Full proofs and technical lemmas | The marked appendix (may not be read) |
| Code, data, slides | Not part of the submission; see the reproducibility skill |

## Pitfalls

- A key lemma that exists only in the appendix.
- A link to an "online appendix" or a cloud-hosted full version in the paper.
- Counting references inside the 15 pages (they are excluded; the appendix placement is separate).

## Output

```text
[Body pages excl. references] <n> [Appendix marked] yes/no [Online appendix link absent] yes/no
```

## Reverify each cycle

- The appendix sentence.
