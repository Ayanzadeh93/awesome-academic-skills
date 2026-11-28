---
name: asplos-writing-style
description: Use when revising sentences for a ASPLOS reviewer. Puts the claim on the first page. Does not count pages.
---

# ASPLOS: writing style

Lead with the claim this venue reviews. The claim crosses architecture, languages, or operating systems. A pure theory proof belongs at a theory venue. A chip-only design-automation paper belongs at DAC. The submission has to be self-contained in the 11 pages.

Do not open with a history of the field. A number in the prose needs a table, a theorem, or a stated source. The page count belongs to `asplos-submission`.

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
[ASPLOS writing-style] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- ASPLOS 2026 call: full submissions must not exceed 11 pages of single-spaced two-column text, US Letter. The limit includes text, figures, tables, and footnotes. References and appendices are outside the limit. The paper must stand without the appendix. Accepted papers and major revisions may use 2 more pages, so 13.
- ASPLOS 2026 used a revise process. A revision may use the longer camera-ready length. Read the current call before treating that as this year's rule.
- ASPLOS 2026 posted separate poster instructions. Open those. Do not reuse another conference's board.
