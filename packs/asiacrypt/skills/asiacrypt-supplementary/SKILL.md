---
name: asiacrypt-supplementary
description: Use when deciding what goes into Asiacrypt supplementary material: the optional clearly marked appendix or separate file, the lack of a page limit, the committee's freedom not to read it, and the invitation to include earlier IACR reviews. Does not pack the paper.
---

# Asiacrypt supplementary material

## What the 2026 submission page states

"Optionally, if an author desires, a clearly-marked supplementary material can be appended to the submission. Alternatively, the auxiliary supporting material can be submitted as a separate file from the submission. The supplementary material has no prescribed form or page limit and might be used, for instance, to provide background definitions, program code, additional experimental data, etc. The IACR encourages authors to include in their supplementary material responses to reviews from previous IACR events, if any. The reviewers are not required to read the auxiliary supporting material, and submissions should be intelligible without it. The final published version of an accepted paper is expected to closely match the submitted version, without the supplementary material."

Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/papersubmission.php. Page counting is separate: the 28-page limit is "excluding the references and auxiliary supporting material", but "all parts of the paper before the references count towards the above page limit". An appendix placed before the references counts. A clearly marked supplement after them does not.

## What belongs where

| Content | Place |
|---|---|
| Statement of the main result and the proof of it | Main body, within 28 pages |
| Routine calculations, long proofs of lemmas | Appendix before the references only if it fits in 28 pages, else supplementary |
| Background definitions the paper cites | Supplementary |
| Extra experiment data, parameter sweeps | Supplementary |
| Program code | Supplementary, anonymized |
| Responses to reviews from a previous IACR event | Supplementary |

## Pitfalls

- Moving an essential lemma to the supplement. The reviewers need not read it, so the paper must stand without it.
- Putting the appendix before the references and exceeding the 28 pages.
- Forgetting that the published version drops the supplement. If a claim depends on it, bring it into the paper.

## Output

```text
[Paper intelligible without supplement] yes/no [Pages before references] <n> / 28
[Supplement clearly marked or separate file] yes/no [Code anonymized] yes/no/n.a.
```

## Reverify each cycle

- The supplementary paragraph and whether the page limit definition changed.
