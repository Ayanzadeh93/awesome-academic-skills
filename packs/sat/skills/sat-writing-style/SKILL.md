---
name: sat-writing-style
description: Use when drafting a SAT paper: self-containment within the page limit, contribution per page, theory versus engineering writing, the call's generative-AI rule and LIPIcs conventions. Based on the 2026 call. Does not rewrite prose for you.
---

# SAT writing style

## What the call asks of the text

- Long and short papers should contain original research with sufficient detail to assess merits and relevance.
- Long and short papers are judged by the same quality standards and are expected to have a similar contribution-per-page ratio.
- Papers must be self-contained in the chosen page limit. Reviewers are not required to read appendices.
- Applications and case studies must describe details, weaknesses and strengths of the approaches in sufficient depth.
- Tool papers report the design and implementation and the novel features.

Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp.

## Generative AI

SAT 2026 adopted the AAAI policy: papers that include text generated from an AI system are prohibited unless the text is presented as part of the paper's experimental setup. Using AI systems for editing or polishing author-written text is not prohibited. AI systems cannot be authors or citable sources, and authors assume full responsibility for the content, including plagiarism checks and the veracity of all text. Do not paste generated paragraphs into a draft.

## Theory papers

- State the main theorem in the introduction, with its model of computation.
- Give the proof idea in the body and the full proof in an appendix if it does not fit, but make the body enough to believe the statement.
- Define every notion once. SAT readers span proof complexity, solvers and applications, so avoid unexplained abbreviations.

## Engineering and experimental papers

- Say what is new in the solver, the encoding or the heuristic, and what it costs.
- Report negative or mixed results honestly. The call welcomes "insightful findings based on rigorous experimentation".
- Make clear what is a general technique and what is a tuning of parameters for the benchmark set.

## Applications and case studies

State the problem, the encoding, the size of instances, the solver used and why it was chosen. The call says these papers are not expected to introduce new solving methods, but the encoding or the lessons should be useful to others.

## Structure

| Section | Purpose |
|---|---|
| Introduction | Problem, gap, contribution list |
| Preliminaries | Notation needed by the contribution |
| Contribution | Method, theorem or tool design |
| Evaluation or analysis | Benchmarks, setup, results |
| Related work | Nearest approaches |
| Conclusion | Limits and open questions |

## Output

```text
[Self-contained in the page limit] yes/no [Contribution list with pointers] yes/no
[No AI-generated text outside the experimental setup] yes/no
[Weaknesses stated] yes/no [Appendix not needed to believe the main claim] yes/no
```

## Reverify each cycle

- The AI policy and the page limits on the live call.
