---
name: disc-reproducibility
description: Use when making a DISC paper verifiable: full proofs of all claims in the submission, an explicit model, pseudocode that matches the proofs, and any experiment described fully. The 2026 call has no reproducibility checklist. Does not run a checker.
---

# DISC reproducibility

## What the call requires

The 2026 call says "all ideas necessary for an expert to fully verify the central claims in a paper, including experimental results, should be included in the submission". It also says "the submission must contain all necessary details, including full proofs of all claims in the paper". The call has no reproducibility checklist, no artifact track and no required form. Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/. The items below are advice built on that sentence.

## What a verifier needs

| Item | Provide |
|---|---|
| Model | Processes, communication, timing, failures, adversary, initial knowledge |
| Problem | Safety, liveness, termination and complexity measures, defined formally |
| Algorithm | Pseudocode with a line-by-line link to the proof |
| Proof | Every lemma proved or cited with its exact statement |
| Bound | Which parameters it depends on and whether it is worst case, expected or with high probability |
| Experiment | Environment, workload, faults, versions, number of runs |

## Consistency checks

- Every symbol in the theorem is defined in the model.
- Each lemma used in the main proof is proved, or cited with a reference that states it in the same model.
- Probabilistic claims name the probability space and the event.
- Lower and upper bounds use the same cost measure.
- The pseudocode and the proof agree on what a step, a round and a message are.

## Length and the first 15 pages

There is no page limit for regular papers, and the call encourages using the "full version". Put the verification material after the 15-page window if it will not fit. The committee reads that material "at its discretion", so the 15 pages must make the claims believable by themselves.

## Software and data

The call describes no code-submission step. A brief announcement may be used to announce "a software distribution". If you host code, keep the link out of the anonymous submission unless it is anonymised.

## Output

```text
[Model formal] yes/no [All central claims proved in the submission] yes/no
[Pseudocode matches proof] yes/no [Experiment described to rerun] yes/no/n.a.
```

## Reverify each cycle

- Whether the next call adds a checklist or artifact step.
