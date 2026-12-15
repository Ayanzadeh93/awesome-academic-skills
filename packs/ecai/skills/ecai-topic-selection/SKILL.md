---
name: ecai-topic-selection
description: Use when judging whether a paper belongs in the ECAI Main Track, the Responsible AI track or PAIS, or whether IJCAI, AAAI, NeurIPS, a specialist venue or a journal is a better home. Tests fit against the 2027 call. Does not draft the paper.
---

# ECAI topic selection

## What the 2027 call is after

The Main Track "welcomes significant, original, and previously unpublished research on all aspects of artificial intelligence", and asks for work that introduces new AI problems, advances AI methods, opens new application domains or crosses disciplinary boundaries within AI. The 30th ECAI is in Athens, 2 to 7 October 2027, under the European Association for Artificial Intelligence.

The listed areas are computer vision; constraints and satisfiability; data mining and knowledge discovery; fairness, ethics, safety and trustworthy AI; game theory and economic paradigms; human-AI interaction; intelligent robotics; knowledge representation and reasoning; large language models and agentic AI; machine learning; multiagent systems; multidisciplinary AI; natural language processing and generative AI; planning and search; uncertainty in AI.

Read on 2026-12-09; the call went up on 4 December 2026.

## Which track

| Your paper | Where |
|---|---|
| New problem, method, theory or empirical result in any AI area | Main Track |
| Contribution that advances trustworthy, safe, fair or accountable AI, technical or societal | Responsible AI track within the main submission |
| A deployed or emerging application, with lessons learned | PAIS, which is single-blind |

The Main Track call sends novel applications to PAIS, so an application paper whose contribution is the deployment belongs there.

## Fit tests

1. **Does it make sense to an AI reader outside your subfield?** ECAI is broad. A paper that only a narrow community can judge fits a specialist venue better.
2. **Is the contribution about AI, not only an AI tool?** Say which problem, method or domain is new.
3. **Can it be stated in 7 pages plus references?** The main text is limited to 7 pages.
4. **Can an author be in Athens?** At least one author must register and present in person.

## Choosing among homes

This is judgment, not an ECAI statement.

| Paper weight | Natural home |
|---|---|
| Wide-reaching AI result, any area | ECAI, IJCAI or AAAI |
| Large empirical machine learning advance | NeurIPS, ICML or ICLR |
| Knowledge representation or reasoning, deep | KR or a specialist logic venue |
| Multiagent theory | AAMAS |
| Planning | ICAPS |
| Data mining at scale | KDD or ECML PKDD |

## Worked judgement calls

**An LLM agent that plans household tasks, tested on three benchmarks.** Fits the large language models and agentic AI area, and planning and search if you analyse the planner. Show where it fails.

**A fairness audit of a hiring model in one country.** Fits the Responsible AI track if it contributes methods or evidence beyond one case.

**A reasoning engine used in a hospital for two years.** PAIS, with lessons learned.

## Output

```text
[ECAI fit] good / arguable / poor
[Track] Main / Responsible AI / PAIS / elsewhere
[Area] <one of the 15 areas>
[Gap to close] <one item>
```

## Reverify each cycle

- Topic areas, the Responsible AI track and the PAIS split.
