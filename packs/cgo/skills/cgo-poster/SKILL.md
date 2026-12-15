---
name: cgo-poster
description: Use when designing a poster for CGO 2027, whose site lists a Student Research Competition and workshops, for a code generation or optimization result. One claim, a code or IR picture and a spoken tour. The papers call describes no poster track. Does not assume a board size.
---

# CGO poster

## What the pages say

The 2027 CGO site lists a Student Research Competition alongside the main conference, artifact evaluation and workshops and tutorials. The papers call describes no poster submission or board dimensions, and the pages read do not describe the competition's rules. Read the Student Research Competition page and the programme before you print. Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

## One sentence above the fold

```text
<Technique or tool> changes <code or IR pattern> to improve <metric> on <benchmarks and hardware> by <how much>, and it does not help when <condition>.
```

## Layout

| Zone | Content |
|---|---|
| Title strip | Title, authors, QR code to the artifact |
| Left | A short code or IR example that shows the problem |
| Centre | The pass or pipeline as a diagram, then the headline plot |
| Right | Benchmarks, baselines with flags, hardware, overheads, limits |
| Bottom | Contact, archive identifier, badge if awarded |

## Show the setup plainly

A small box with compiler versions and flags, hardware, benchmark suite and number of runs. Visitors judge a performance claim by it.

## Make figures robust

The call asks for plots that work in black and white. The same goes for a poster: use markers and patterns, and label axes legibly.

## Reading distance

Large type for the claim and headings. A single clear before-and-after code snippet. Figures legible from two metres.

## Spoken tour

60 seconds: code example, idea, result, limit. Three minutes: add the strongest baseline, the compile-time cost and one failure case.

## Printing

Print early, bring a spare, check fonts. Do not assume a print shop at the venue.

## Output

```text
[Poster route] <from the programme or SRC page> [Size and orientation] <from instructions>
[Claim sentence] <text> [Setup box] yes/no [QR to artifact] yes/no
[60 s tour] rehearsed: yes/no
```

## Reverify each cycle

- The Student Research Competition rules and board dimensions.
