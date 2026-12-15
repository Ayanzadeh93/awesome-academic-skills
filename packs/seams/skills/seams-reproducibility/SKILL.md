---
name: seams-reproducibility
description: Use when making a SEAMS paper verifiable: the verifiability criterion for full papers, anonymised online material during review, the separate artifact track with badges, and what to record for adaptive and learning-based systems. Does not certify results or award badges.
---

# SEAMS reproducibility

## What the 2027 call states

Verifiability is one of the criteria for full papers. Additional online material for a submission must be anonymised. Artifacts go to a separate artifact track, which awards badges. Read on 2026-12-10 from the research track page.

The call text this skill read did not require an artifact at submission. Do not read that into it, but a full paper is judged on verifiability, so supply what you can.

## What goes in the material

```text
README.md      what it is, how it maps to the paper's results
managed system, or a way to obtain it, with versions
adaptation logic and configuration
scenarios      the environment traces or generators, and the seeds
scripts        analysis and plots
environment    Dockerfile or pinned versions
LICENSE
```

State seeds, repetitions and the length of each run. If results vary run to run, say what range to expect.

## Anonymity for online material

- Use an anonymous mirror, not a personal repository.
- Remove names, institutions and project names from files, comments and licences.
- Check commit history and file properties.

```bash
git log --format='%an <%ae>' | sort -u
grep -RIiE 'surname|university of|lab' . | head
```

## Adaptive and learning-based systems

Record the environment, the scenarios and the versions of the managed system, since adaptive behaviour depends on all three. For a learned component, record the model, data, training protocol and the version. For a language model in the loop, record the name, version, date, prompts and settings, since outputs change.

## If you cannot share

Say so in the paper with the reason, such as a proprietary managed system or an NDA. Offer what you can: a simulator, a stand-in system, scenarios and analysis scripts.

## After acceptance

The separate artifact track awards badges. The call text this skill read did not give badge names or dates, so read the artifact track page when it appears. Archive the version that matches the paper.

## Output

```text
[Online material] anonymous / none, absence explained
[Mapping to results] yes/no [Seeds and repetitions] yes/no
[Environment versions recorded] yes/no [Model and LLM details] yes/no/not used
```

## Reverify each cycle

- The anonymity rule for material and the artifact track's rules.
