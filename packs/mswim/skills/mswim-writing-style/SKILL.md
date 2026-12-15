---
name: mswim-writing-style
description: Use when drafting an MSWiM paper: the call asks for high-quality original work emphasizing rigorous performance evaluation, with full papers presenting new research and short papers for early ideas, and states no template or style rule. Does not write the text.
---

# MSWiM writing style

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/MSWIM-2026.

- "High-quality original papers are solicited. Papers must be unpublished and must not be submitted for publication elsewhere."
- Full papers present "new research related to the theory or practice" of modeling, analysis and simulation of mobile and wireless systems; short papers "complement mature results and foster discussion and exchange of novel ideas at an early stage".
- The call names no template, page limit, anonymity rule or style requirement. Take them from the official site and the submission system.

## Structure advice (not in the call)

| Section | Aim |
|---|---|
| Introduction | The system, the problem and the claim, with the metric |
| Model | Assumptions, notation and why they are realistic |
| Analysis or protocol | The method, with derivations or pseudocode |
| Evaluation | Simulator or testbed, parameters, baselines, confidence intervals |
| Conclusion | Limits of the model and what holds outside it |

Since the venue stresses "rigorous performance evaluation", state the model's assumptions and show where they matter.

## Output

```text
[Claim with metric in the abstract] yes/no [Assumptions listed] yes/no [Baselines named] yes/no [Template from official site] yes/no
```

## Reverify each cycle

- The call for any template or length rule.
