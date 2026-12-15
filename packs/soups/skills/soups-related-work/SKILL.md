---
name: soups-related-work
description: Use when positioning a SOUPS paper: citing prior usable-security work, the SoK bar of a new taxonomy or argument beyond a survey, the replication rules to state why, differences and comparison, and the overlap note for related submissions. Does not choose citations.
---

# SOUPS related work

## What the call states

Read on 2026-12-15 from https://www.usenix.org/conference/soups2025/call-for-papers (2025 call).

- Papers must "cite related work" and "clearly indicate the innovative aspects of the work or lessons learned".
- SoK papers "should draw on prior work to put forth a new taxonomy, argument, or observation in an area in which substantial work has already been done" and "should be more than a survey or summary of prior work".
- Replication papers: "Authors should clearly state why they conducted a replication study, describe the methodological differences precisely, and compare their findings with the results from the original study." They "should use currently accepted methodologies and technologies" and may follow the original protocol or vary key variables, for example a different population.
- Overlap: any overlap with work under submission, previously published, or submitted elsewhere before the notification deadline "must be documented in an explanatory note sent to the chairs". Technical reports such as arXiv are exempt.

## Method

1. Group prior work by the question it answers, not by year.
2. State the gap in one sentence, in terms of population, context, method or finding.
3. For a replication, add a table: original claim, original method, your method, difference, result.
4. For a SoK, state the taxonomy or argument in the first page and show how it changes the reading of prior work.
5. Cite your own earlier work in the third person.

## Output

```text
[Gap sentence] <text> [Replication table] yes/no/n.a. [SoK contribution beyond survey] yes/no/n.a. [Overlap note needed] yes/no
```

## Reverify each cycle

- The SoK, Replication and overlap paragraphs.
