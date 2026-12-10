---
name: icst-related-work
description: Use when positioning an ICST paper against testing, analysis and verification literature under double-blind review: preprints, concurrent submission, self-citation and the reference screening the 2027 call announces. Does not run the search.
---

# ICST related work

## What to position against

A testing paper is read against the nearest technique and the standard benchmark. Name the closest approach in each family that applies: random and fuzzing, search-based, symbolic and concolic, model-based, mutation-based, learning-based, and LLM-based test generation. For empirical work, name the studies that asked the same question on other subjects.

## A table in place of a survey

| Work | Subjects and language | Technique | Metric | What it does not show | This paper |
|---|---|---|---|---|---|

With 10 pages including everything, one table and a paragraph of synthesis replace a page of summaries.

## Self-citation and anonymity

The call requires double-blind review. Authors' names are omitted, references to their prior work are in the third person, and artifacts are anonymised. A submission that does not follow this may be rejected without further review. Write "prior work [14] proposed" and not "we previously proposed".

## Preprints

The call says authors may upload preprints to arXiv or similar sites, but must avoid specifying that the manuscript was submitted to ICST 2027. Do not cite your preprint in the submission, and do not announce the submission on social media in a way that reveals the paper.

## Overlap and concurrent submission

The call asks authors to comply with the IEEE plagiarism guidelines. A submission must not have been published elsewhere and must not be under review elsewhere while under review for ICST. It must comply with the IEEE policy on authorship. If your paper extends a workshop paper or a journal paper, say what is new and expect that to be checked.

## Reference screening

Submissions undergo reference screening that may use automated tools. The call says every flag needs human verification and that a failed database match alone does not establish fabrication, but confirmed serious fabrication can lead to rejection, including desk rejection. Check that each reference exists, has the right details and supports the claim you attach to it. Do not accept a reference list produced by a language model without checking.

## Replications

The call welcomes replication studies. Cite the original, say what you kept and what you changed, and say what you learned. Reviewers will look for a fair account of the original.

## Concurrent work

Cite a close result that appeared after your idea, say how the setting differs, and do not claim a priority you cannot show.

## Output

```text
[Technique families cited] <list> [Comparison rows] <n>
[Own work in third person] yes/no [Preprint names ICST] no
[References verified one by one] yes/no [Overlap check] clear / <conflict>
```

## Reverify each cycle

- Preprint wording, the concurrent-submission rule and the reference screening policy.
