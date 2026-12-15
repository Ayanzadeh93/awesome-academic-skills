---
name: ecir-related-work
description: Use when positioning an ECIR paper against prior retrieval and recommendation work under double-blind review: preprints, technical reports, dual submission, workshop papers and anonymity. Does not run the literature search.
---

# ECIR related work

## What to position against

An IR reader looks for the closest retrieval model, the standard test collection and the strongest tuned baseline. Name the nearest approach in each family: sparse, dense, learned sparse, late interaction, reranker, and generative or retrieval-augmented. For recommendation, name the closest collaborative, content-based or sequential method. For evaluation papers, name the metric or protocol you are replacing and why.

## A table in place of a survey

| Work | Task and collection | Model class | What it does not show | This paper |
|---|---|---|---|---|

With 12 pages, a table and a paragraph of synthesis usually replace two pages of summaries.

## Self-citation and anonymity

Full, short, replicability and IR-for-Good papers are double-blind or double-anonymous. Cite your own earlier work in the third person and include it when relevant. Resource papers are single-blind, because the resource may not be anonymisable, so they need not hide authors.

## The preprint rule

The 2027 calls allow papers already available as a technical report, for example on arXiv, but say it puts anonymity at risk. Their guidance:

- Do not cite your own technical report in the submission.
- Make an effort to avoid anything that breaks blindness.
- Do not publish at arXiv at the same time as the ECIR submission, a few days before it, or during the reviewing period. The replicability and IR-for-Good calls state this explicitly.
- Reviewers are told to refrain from trying to break blindness, but a preprint can still cause trouble.

The IR-for-Good call also suggests not reusing the exact title and abstract, in case the preprint is searchable.

## Overlap and dual submission

A submission should be substantially different from work already published, accepted, or under review elsewhere. The exceptions are papers presented at workshops or conferences without proceedings, and papers that exist only as a technical report.

## Replicability papers cite differently

Say which paper or papers you reproduce, why they matter, and what the original authors reported. Expect reviewers to ask whether the original is central or marginal to IR, whether baselines represent the algorithm types available, and what new insight the reproduction adds.

## Concurrent work

Cite a close result that appeared after your idea, say how the setting differs, and do not claim a priority you cannot show.

## Output

```text
[Closest methods named] <n> [Comparison rows] <n>
[Own work in third person] yes/no [Technical report cited] no
[Preprint timing] none / <date vs deadline> [Overlap check] clear / <conflict>
```

## Reverify each cycle

- The preprint wording and the dual-submission exceptions.
