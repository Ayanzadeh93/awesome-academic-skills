---
name: gd-reproducibility
description: Use when making a GD paper verifiable: fully substantiated claims in the text or a marked appendix, defined drawing conventions and measures, datasets and code described, and the AI and user-study declarations. The call has no checklist. Does not run a checker.
---

# GD reproducibility

## What the call requires

"The claims of long and short papers should be fully substantiated", with overflow in a clearly marked appendix. The call has no reproducibility checklist, no artifact step and no data-sharing rule. It does require a generative-AI declaration when AI is used, and a user-study ethics declaration for human-subject data, both via macros. Read on 2026-12-15 from https://graphdrawing.github.io/gd2026/pages/cfp. The items below are advice.

## What a verifier needs

| Item | Provide |
|---|---|
| Graph class | Exact definition and any restriction such as planar, connected or bounded degree |
| Drawing convention | The rules a drawing must satisfy, stated formally |
| Measure | Definition of each quality measure and its normalisation |
| Algorithm | Pseudocode and the data structures behind the running time |
| Proof | Each lemma proved in the text or in the appendix |
| Experiment | Graph sets, versions, parameters, machine, seeds, time limits |
| Study | Task, procedure, analysis and ethics, if human subjects took part |

## Consistency checks

- Every figure that illustrates a construction matches the proof.
- Each bound is labelled with the parameters it depends on.
- Running times are stated for a model of computation.
- The measures in the experiment are the ones defined in the preliminaries.
- Numbers in tables match the text.

## Where it goes

Content that does not fit in 500 lines for a long paper or 250 for a short paper goes in the appendix, which has no length limit. Accepted papers "will have additional space to facilitate incorporating reviewer comments."

## Code and data

The call does not ask for code. If code or datasets exist, state the platform and versions in the paper. Do not add an identifying link to the anonymous submission. If it helps reviewers, use an anonymised repository.

## Declarations

- `\GAIDecl` for the generative-AI declaration.
- `\USEDecl` for the user-study ethics declaration.

## Output

```text
[Claims substantiated in text or appendix] yes/no [Definitions formal] yes/no
[Experiment described to rerun] yes/no/n.a. [Declarations present] yes/no/n.a.
```

## Reverify each cycle

- Whether the next call adds a checklist or artifact step.
