---
name: gd-experiments
description: Use when a GD paper rests on experiments or a user study, mostly Track 2: benchmarks, layout quality metrics, tools, cognitive studies, the user-study ethics declaration and honest claims. The call sets no protocol, so this is advice. Does not run the study.
---

# GD experiments

## What the call says

Track 2 covers "experimental evaluations of graph drawing and network visualization related algorithms, the development and/or evaluation of related libraries and tools". Its topics include "Benchmarks and experimental studies" and "Cognitive studies on network visualization aesthetics and user interaction". The call also says that if a paper uses data from human subjects, collection and use "should have been conducted carefully and should adhere to ethical standards for responsible research practice, as well as data protection regulations", and that a user-study ethics declaration is added with `\USEDecl`. The call sets no benchmark list or statistical protocol. The design advice below is community practice. Read on 2026-12-15 from https://graphdrawing.github.io/gd2026/pages/cfp.

## Algorithm and layout experiments

| Decision | Write down |
|---|---|
| Graph sets | Source, size distribution, density, whether generated or real |
| Competitors | The closest layout or algorithm, with versions and parameters |
| Measures | Crossings, stress, area, bends, angular resolution, runtime, memory |
| Machine | Hardware, language, compiler, time limit |
| Repetition | Number of runs per graph, seeds, and how variation is reported |

Report where the proposed method loses. A figure with sample drawings beside the metrics lets the reader judge readability.

## User studies

| Decision | Write down |
|---|---|
| Task | What participants did and the independent variables |
| Participants | Number, background and how they were recruited |
| Procedure | Training, stimuli, order and counterbalancing |
| Analysis | The tests, effect sizes, the correction for multiple comparisons |
| Ethics | Approval or exemption, consent, data protection |

Include the `\USEDecl` declaration. It is formatted in the front matter and does not count towards the line limit.

## Claims

- Do not claim that a layout is "more readable" from a metric alone. Say which measure improved.
- Say which graph classes the results cover.
- If a result is from a user study, state the population and the limit on generalisation.

## Where results go

The main experiment belongs in the line-limited text. Tables for every graph and extra studies may go in a clearly marked appendix, which reviewers read at their discretion.

## Output

```text
[Graph sets and competitors described] yes/no [Variation reported] yes/no
[Ethics declaration \USEDecl] yes/no/n.a. [Main result inside the line limit] yes/no
```

## Reverify each cycle

- The ethics policy, the declaration macros and the Track 2 topics.
