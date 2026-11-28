---
name: asplos-topic-selection
description: Use when deciding whether a paper belongs at ASPLOS rather than ISCA, OSDI, and PLDI. Tests the claim against what ASPLOS reviews. Does not audit the PDF.
---

# ASPLOS: topic selection

Use this before a draft exists. The PDF audit is `asplos-submission`.

The claim crosses architecture, languages, or operating systems. A pure theory proof belongs at a theory venue. A chip-only design-automation paper belongs at DAC. The submission has to be self-contained in the 11 pages.

If the claim fails, name the other venue and stop.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://www.asplos-conference.org/asplos2026/cfp/
- https://www.asplos-conference.org/asplos2026/cfp/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from ISCA | The paper is in the wrong format | Rebuild from the call above |
| A claim ASPLOS does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[ASPLOS topic-selection] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- ASPLOS 2026 call: full submissions must not exceed 11 pages of single-spaced two-column text, US Letter. The limit includes text, figures, tables, and footnotes. References and appendices are outside the limit. The paper must stand without the appendix. Accepted papers and major revisions may use 2 more pages, so 13.
- ASPLOS 2026 used a revise process. A revision may use the longer camera-ready length. Read the current call before treating that as this year's rule.
- ASPLOS 2026 posted separate poster instructions. Open those. Do not reuse another conference's board.
