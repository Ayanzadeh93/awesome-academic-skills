---
name: ecml-pkdd-related-work
description: Use when positioning an ECML PKDD paper against machine learning and data mining literature under double-blind review, with references counted inside the 16 pages. Covers self-citation, preprints and concurrent work. Does not search papers for you.
---

# ECML PKDD related work

## Two readerships, one section

ECML PKDD reviewers come from machine learning and from knowledge discovery and data mining. Related work that cites only one side reads as narrow to the other. Name the neighbouring approach in each community and say what your paper does that they do not.

## Make it a comparison, not a list

| Prior work | Setting | What it assumes | What it misses | This paper |
|---|---|---|---|---|

Fill one row per paper that a reviewer would expect. Reviewers judge novelty and technical quality, so each row should end with a testable difference.

## References are inside the limit

The 16 pages include references, so every entry costs space.

- Cite the work you compare against, not every paper on the topic.
- Prefer one survey over ten older papers when the survey covers them.
- Use a compact style, with abbreviated venues and no URLs for papers that have a DOI.

## Self-citation under double-blind review

Authors are not known to reviewers or area chairs. Cite your own papers neutrally ("Lee et al. [7]") and include them where they are relevant, because omitting your own closest work reads as a novelty gap. Do not write "our previous work" or link a repository that reveals you.

## Preprints and concurrent work

- Your own non-anonymous preprint of this paper may exist online, but must not be cited in the submission, and reviewers are asked not to search for it.
- Technical reports and papers from workshops without proceedings may be submitted, but should not be cited in the submitted paper to protect anonymity.
- If someone posted a close result after your idea, cite it, say how the setting differs, and do not claim priority you cannot show.

## Dual submission

Papers identical or substantially similar to work published or submitted elsewhere are rejected without review, and the same work may not be under review elsewhere during the review period. If your related-work section reuses sentences from another submission, rewrite it.

## Output

```text
[ML-side neighbours] <n> [KDD-side neighbours] <n>
[Comparison rows] <n> [Closest work stated with its difference] yes/no
[Own work cited neutrally] yes/no [Preprint cited] no
[Reference pages] <n> of 16
```

## Reverify each cycle

- References-in-limit rule, preprint wording and the dual submission paragraph.
