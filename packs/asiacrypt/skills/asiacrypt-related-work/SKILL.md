---
name: asiacrypt-related-work
description: Use when writing or auditing related work for an Asiacrypt submission: citing in the third person, not omitting or masking your own earlier work, handling an ePrint version and responses to earlier IACR reviews, and comparing schemes on assumptions and costs. Does not search the literature.
---

# Asiacrypt related work

## What the 2026 submission page requires

- Submissions are "blind-refereed and thus must be anonymous, with no author names, affiliations, acknowledgments, or obvious references".
- The page allows preprints: "submissions may already be uploaded to preprint servers such as IACR's Cryptology ePrint Archive or arXiv".
- The page "encourages authors to include in their supplementary material responses to reviews from previous IACR events, if any".
- Submissions must not "substantially duplicate work that any of the authors has published elsewhere or has submitted in parallel to a journal or any other conference/workshop with published proceedings", and the IACR policy on irregular submissions "will be strictly enforced".

Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/papersubmission.php. The page does not say how to cite your own earlier work in the text. The pointer to "obvious references" means the usual practice applies: cite your own prior work in the third person, do not delete it, and do not write "our previous paper". That practice is advice, not a rule quoted from the page.

## What to include

| Item | Why |
|---|---|
| The closest prior scheme or result for each claim | Reviewers decide novelty against it |
| Assumptions and model of each competitor | A better bound under a stronger assumption is not an improvement |
| Costs on the same metric (sizes, rounds, communication, cycles) | Comparable columns in one table |
| Your earlier versions, including an ePrint | Say how the submission differs, in the third person |
| Responses to earlier reviews, if the paper was rejected elsewhere at an IACR event | The page invites them in the supplementary material |

## Pitfalls

- A related-work section that lists papers without saying how each differs from yours.
- Comparing against a weaker baseline because the stronger one uses a different model.
- Omitting your own relevant paper to keep anonymity. The reviewer then cannot place the work.
- Leaving a draft with names in an ePrint link that reveals identity in the text. Preprints are allowed, but the submission itself stays anonymous.

## Output

```text
[Closest prior work per claim listed] yes/no [Same model and metric in comparison tables] yes/no
[Own earlier work cited in third person] yes/no [Parallel-submission check] clear/<issue>
```

## Reverify each cycle

- The anonymity paragraph, the preprint sentence and the duplicate-submission paragraph.
