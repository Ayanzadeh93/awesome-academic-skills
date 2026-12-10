---
name: icsa-related-work
description: Use when positioning an ICSA paper against software architecture literature under double-anonymous review: self-citation, concurrent and prior publication, the anti-plagiarism tool and what to compare against. Does not run the search.
---

# ICSA related work

## What to position against

A software architecture paper is read against the nearest work on the same architectural object. Name the closest prior work on decisions and rationale, styles and patterns, quality attribute trade-offs, architecture recovery and erosion, or architecture in practice. For a method paper, name the closest method. For an empirical paper, name the studies that asked the same question about other systems.

## A table in place of a survey

| Work | Architectural object | Method | Subjects | What it does not show | This paper |
|---|---|---|---|---|---|

With 10 pages including everything, one table and a paragraph of synthesis replace a page of summaries.

## Self-citation and anonymity

Technical research papers are double-anonymous. Cite your own work in the third person, as "prior work [9] showed", and do not write "our earlier study". A submission that fails the anonymity rules is desk-rejected without review, according to the 2027 call. Read on 2026-12-10.

## Prior and concurrent publication

The call says papers must not be published or under review elsewhere. An anti-plagiarism tool is used on submissions, so a paper that extends a workshop or a journal paper must say what is new, and you should expect the overlap to be checked.

## Author list

Changes to the author list are not allowed after submission, so decide who counts as an author before the abstract deadline, not after the review.

## Practitioner and grey literature

Architecture research often draws on practitioner reports, blogs and talks. Cite them as what they are, and do not present an opinion piece as a study.

## Models, standards and frameworks

If you build on a standard, such as an architecture description standard, or a framework like an architecture evaluation method, cite the version you used and say where you departed from it.

## Concurrent work

If a close result appeared after your idea, cite it, say how the setting differs and do not claim a priority you cannot show.

## Output

```text
[Architectural object] <named> [Comparison rows] <n>
[Own work in third person] yes/no [Overlap with own earlier papers] clear / <what is new>
[Author list final] yes/no
```

## Reverify each cycle

- The anonymity rule, the overlap policy and the author-list rule.
