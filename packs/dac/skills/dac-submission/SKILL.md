---
name: dac-submission
description: Use when auditing a DAC PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper.
---

# DAC: submission

The claim is about automating the design of hardware or electronic systems: synthesis, verification, physical design, or a design method. A microarchitecture result belongs at ISCA, MICRO, or HPCA.

Format: The DAC template for that year. Do not submit an ISCA or ICCAD template unless DAC names it.

Length: No page limit is stored. Open the current DAC author guidelines before counting pages.

Anonymity: Follow the current DAC double-blind rule. Remove names from the review PDF if the call requires it.

Count pages in a viewer. A text extraction cannot see the cap.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://www.dac.com/
- https://www.dac.com/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from ICCAD | The paper is in the wrong format | Rebuild from the call above |
| A claim DAC does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[DAC submission] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current DAC author guidelines before counting pages.
- Read the current DAC response rule. Do not import a conference rebuttal from another hardware venue.
- DAC has a designer and poster track in many years. Confirm this year's track before you choose a board.
