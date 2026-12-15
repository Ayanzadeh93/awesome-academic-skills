---
name: ppsn-poster
description: Use when designing the PPSN poster, the main way every accepted paper is presented: DIN A0 portrait, one claim, an algorithm picture, a convergence or performance plot, a QR code to the archive and a spoken tour. Based on the 2026 instructions. Does not assume other dimensions.
---

# PPSN poster

## What the instructions say

All accepted papers are presented during the poster sessions. "Posters must be prepared in DIN A0 portrait (i.e., vertical) format." The pages read give no more detail, such as printing services, the number of sessions or the presenter rules. Read the programme before you print. Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/.

DIN A0 is 841 mm by 1189 mm, so portrait means 841 mm wide and 1189 mm tall.

## One sentence above the fold

```text
<Algorithm or result> <improves or explains> <measure> on <problem class> within <budget>, and it does not <limit>.
```

## Layout for portrait A0

| Zone | Content |
|---|---|
| Title strip | Title, authors, QR code to the archive and the paper |
| Upper block | The problem and why current heuristics fall short, with a small landscape or example |
| Middle block | The algorithm as a diagram or compact pseudocode, then the headline plot |
| Lower block | Experimental setup, a second result, statistics and threats |
| Footer | Take-home messages, contact, archive identifier |

Portrait posters read top to bottom, so keep one column of flow.

## Plots that work

- Convergence or anytime curves with the budget on the x axis and median with quantiles.
- Performance profiles or empirical cumulative distribution of runtimes.
- A table of the main comparison with the best marked and the test result.
- Markers and line styles in addition to colour.

## Show the setup plainly

A small box with benchmark suite, budget, number of runs, parameter settings and the test used. Visitors check it first.

## Theory posters

State the theorem, draw the proof idea, show an experiment that illustrates the bound, and list open questions.

## Reading distance

Large type for the claim and headings. Figures legible from two metres. Cut text.

## Spoken tour

Use the pitches in `ppsn-oral`: 30 seconds, 2 minutes, 5 minutes.

## Printing

Print early, bring a spare, check fonts and that the PDF is exactly DIN A0 portrait. Do not assume a print shop at the venue unless the organisers say so.

## Output

```text
[Format] DIN A0 portrait [Claim sentence] <text> [Setup box] yes/no
[Plots with markers and legible axes] yes/no [QR to archive] yes/no
[Pitches rehearsed] yes/no [Printed and checked] yes/no
```

## Reverify each cycle

- The poster format and the session schedule on the next edition's site.
