---
name: dac-writing-style
description: Use when revising sentences for a DAC reviewer. Puts the claim on the first page. Does not count pages.
---

# DAC: writing style

Lead with the claim this venue reviews. The claim is about automating the design of hardware or electronic systems: synthesis, verification, physical design, or a design method. A microarchitecture result belongs at ISCA, MICRO, or HPCA.

Do not open with a history of the field. A number in the prose needs a table, a theorem, or a stated source. The page count belongs to `dac-submission`.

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
[DAC writing-style] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current DAC author guidelines before counting pages.
- Read the current DAC response rule. Do not import a conference rebuttal from another hardware venue.
- DAC has a designer and poster track in many years. Confirm this year's track before you choose a board.
