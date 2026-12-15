---
name: itc-reproducibility
description: Use when documenting an ITC paper for repeatability: the 2026 and 2027 calls state no reproducibility, artifact or data-sharing requirement, so this skill lists what to record for test flows and what the calls do say about AI-focused appendices. Does not invent a policy.
---

# ITC reproducibility

## What the calls state

The 2027 and 2026 call PDFs, read on 2026-12-15 from https://www.itctestweek.org/, state no reproducibility checklist, no artifact evaluation, no badges and no data-sharing rule. The only supplementary allowance is that "for AI-focused papers, an appendix of up to 6 pages may be submitted in addition to the main paper". Do not assume more.

## What to record anyway

| Item | Detail |
|---|---|
| Design under test | Name or anonymized description, size, technology |
| Flow | Tools and versions, settings, scripts |
| Fault model and patterns | How faults are enumerated and how patterns are generated |
| Test conditions | Tester, voltage, temperature, frequency |
| Data | Lots, dies, sampling, exclusions |
| AI methods | Model, features, training and test split, hyperparameters |
| What cannot be shared | Proprietary data and why, so reviewers see the limit |

## If you can release

1. Publish scripts and public benchmark results after acceptance.
2. Keep the paper self-contained. The calls do not say reviewers read any link.

## Output

```text
[Flow and versions recorded] yes/no [Proprietary limits stated] yes/no [AI appendix needed] yes/no/n.a.
```

## Reverify each cycle

- Whether the next call adds a data or artifact policy.
