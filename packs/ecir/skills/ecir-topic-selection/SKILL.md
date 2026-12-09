---
name: ecir-topic-selection
description: Use when judging whether a paper belongs at ECIR and in which track: full, short, replicability, resource or IR-for-Good, or whether SIGIR, CIKM, RecSys, WSDM or a journal fits better. Tests fit against the 2027 calls. Does not draft the paper.
---

# ECIR topic selection

## What the 2027 calls are after

ECIR calls itself the prime European forum for original research in Information Retrieval. ECIR 2027 is an in-person conference, 21 to 25 March 2027, at Southampton Football Club. The 2027 submission cycle closed in autumn 2026, with notifications on 7 December 2026, so the rules below are the last published ones. Read on 2026-12-09.

The full-paper call lists these areas: search and ranking (including retrieval-augmented generation and theory); recommender systems; user aspects; system aspects such as efficiency and scalability; conversational search and recommendation; explainability; machine learning and large language models for retrieval and recommendation, including IR in agentic workflows; applications; evaluation research; and societally motivated IR.

Every paper must be relevant to IR. Lack of topical fit is a desk-rejection ground in the replicability call.

## Which track

| Your paper | Track |
|---|---|
| State-of-the-art research with a significant contribution | Full, up to 12 pages |
| Novel idea or preliminary work with empirical or theoretical validation, narrower in scope | Short, up to 6 pages |
| Repeats, reproduces or generalises prior work done by someone else | Replicability |
| A dataset, test collection, tool, protocol or repository | Resource |
| IR work argued to serve a societal outcome | IR-for-Good, 6 to 12 pages |

The replicability call does not accept repeatability papers, where the same team re-runs the same setup.

## Fit tests

1. **Would an IR reader call this IR?** Name the retrieval, recommendation or information-access task.
2. **Is the contribution the right size for the track?** The IR-for-Good call says a 12-page paper with 6 pages of substance is weak, and a 6-page paper is fine if the contribution is worth 6 pages. Apply the same discipline to full and short.
3. **For IR-for-Good: can you argue the social outcome?** The call requires a theory of change for new tools, methods, resources and interventions. Position papers and critiques are exempt.
4. **For replicability: is someone else's result the target?** Same-team repeats are not accepted.

## Choosing among homes

This is judgment, not an ECIR statement.

| Paper weight | Natural home |
|---|---|
| Broad IR result with strong experiments | ECIR, SIGIR |
| Recommender systems | RecSys, or ECIR if framed as IR |
| Knowledge management and mining | CIKM, WSDM |
| Language-model work with only a retrieval tie | ACL venues or ECIR if retrieval is central |

## Worked judgement calls

**A new dense retriever evaluated on three benchmarks.** Full, if the gains hold against tuned baselines. Short if the idea is early.

**A rerun of a published ranking study by another group, with different datasets.** Replicability.

**A test collection for legal search.** Resource, single-blind, with a permanent repository.

**An audit of how a search engine treats a minority language.** IR-for-Good with a theory of change.

## Output

```text
[ECIR fit] good / arguable / poor
[Track] full / short / replicability / resource / IR-for-Good / elsewhere
[IR topic] <one of the listed areas>
[Gap to close] <one item>
```

## Reverify each cycle

- Track list, page limits and whether IR-for-Good stays a core track.
- Whether a 2028 call is out; none was read on the date above.
