---
name: ecml-pkdd-topic-selection
description: Use when judging whether a paper belongs in the ECML PKDD Research track, Applied Data Science track, journal track or PhD Forum, or whether NeurIPS, ICML, KDD, ECAI or a journal is the better home. Tests fit against the call. Does not draft the paper.
---

# ECML PKDD topic selection

## What the calls are after

The Research track asks for high-quality work "in all fields of Machine Learning, Knowledge Discovery, and Data Mining" and judges contribution to the state of the art, technical excellence, potential impact and clarity. The Applied Data Science (ADS) track wants real-world problems, and says methodological novelty is not required but practical relevance, sound grounding and lessons learned are. The journal track runs through the Machine Learning journal and the Data Mining and Knowledge Discovery journal. The PhD Forum takes a short extended abstract from students.

These are the 2026 calls, read on 2026-12-09. The ECML PKDD 2027 site (Eindhoven, 30 August to 3 September 2027) was up but had posted no call yet.

## Choose the track first

| Your paper | Track | Why |
|---|---|---|
| New method, theory or empirical finding in ML, mining or knowledge discovery | Research | Judged on contribution to the field |
| A deployed or deployable system for a real problem, with data and impact described | ADS | The call asks for domain goals, data characteristics, results and, if deployed, the deployment |
| Journal-length work, not an extension of a conference paper, not a survey | Journal | Two cutoffs a cycle; two submissions are needed |
| Early-stage doctoral work | PhD Forum | Extended abstract of up to 2,000 characters plus references |

The ADS page warns that papers are not reallocated between tracks. A method paper sent to ADS because it has one application stays an ADS paper.

## Fit tests

1. **Does the claim survive a change of dataset?** Research reviewers read for transfer; ADS reviewers read for the real problem.
2. **Is the audience both machine learning and data mining?** The conference is a merger of the two communities, so a paper that only one of them can use is weaker.
3. **Can an author attend in person?** The 2026 FAQ states that remote, pre-recorded and proxy presentations are not allowed, and no-show papers may be removed from the proceedings. Settle who travels before you submit.

## Comparing homes

This is judgment, not an ECML PKDD statement.

| Paper weight | Natural home |
|---|---|
| Deep learning advance with large compute and benchmarks | NeurIPS, ICML or ICLR |
| Scalable mining, industry data, large-scale applied study | KDD or ADS here |
| Broad AI paper where ML is one component | ECAI or IJCAI |
| Data mining with SIAM-style numerics | SDM or ICDM |
| Long, carefully argued work with full proofs and studies | the two journals above |

## Worked judgement calls

**A graph neural network that improves a molecule benchmark by a point.** Research, if you show when it fails and why; otherwise a better fit is a venue that rewards benchmark work.

**A churn model deployed at a telecom with an A/B test.** ADS. Say what was deployed, what changed, and what data you can release.

**A survey of time-series foundation models.** The journal track excludes surveys. Look at a journal directly.

## Output

```text
[ECML PKDD fit] good / arguable / poor
[Track] Research / ADS / Journal / PhD Forum / elsewhere
[Attendance] who presents in person
[Gap to close] <one item>
```

## Reverify each cycle

- The 2027 call: tracks, page limit, and whether the journal track and PhD Forum repeat.
