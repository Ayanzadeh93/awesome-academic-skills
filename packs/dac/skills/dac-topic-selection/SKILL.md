---
name: dac-topic-selection
description: Use when deciding whether a paper belongs at DAC rather than ICCAD, DATE, and ISCA. Tests the claim against what DAC reviews. Does not audit the PDF.
---

# DAC: topic selection

Use this before a draft exists. The PDF audit is `dac-submission`.

The claim is about automating the design of hardware or electronic systems: synthesis, verification, physical design, or a design method. A microarchitecture result belongs at ISCA, MICRO, or HPCA.

If the claim fails, name the other venue and stop.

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
[DAC topic-selection] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current DAC author guidelines before counting pages.
- Read the current DAC response rule. Do not import a conference rebuttal from another hardware venue.
- DAC has a designer and poster track in many years. Confirm this year's track before you choose a board.
