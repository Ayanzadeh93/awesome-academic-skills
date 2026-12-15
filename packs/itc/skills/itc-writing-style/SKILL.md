---
name: itc-writing-style
description: Use when writing an ITC paper: up to 10 pages, an abstract of 100 words or fewer, a clear statement of the work's status, contribution, novelty and significance, the competitive selection and the short industrial practice form. Does not rewrite the paper.
---

# ITC writing style

## What the 2027 call states

- A complete paper of "up to 10 pages" and "an abstract of 100 words or less".
- "ITC maintains a competitive selection process. Submissions must clearly describe the work's status, contribution, novelty, and significance."
- "Submissions shorter than 4 pages are rarely accepted."
- "For AI-focused papers, an appendix of up to 6 pages may be submitted in addition to the main paper."
- Lengths on the authors page: 6 to 10 pages (including references) for regular papers and 3 to 5 pages for short industrial practice papers. IEEE-approved templates are used.

Read on 2026-12-15 from the 2027 call PDF and https://www.itctestweek.org/itc-authors-page-2/. The pages give no section structure.

## Structure that serves a test paper

| Part | Make visible |
|---|---|
| Problem | The test, diagnosis or yield problem, with the cost or escape rate it causes |
| Idea | The method or flow in one figure |
| Setup | The design, fault model, tester or tool flow and the data |
| Results | Coverage, test time, volume, area overhead, yield or escape numbers against a baseline |
| Industrial evidence | Silicon, production lots or field data, where available |
| Limits | Designs or defects where it does not help |

## Checks

- State the work's status in the abstract: concept, simulated, silicon-validated or in production.
- Put the headline number with its baseline in the first paragraph.
- For a short industrial paper, lead with the practice problem and the lesson.
- Keep to the page count, and mind that references are counted in the authors-page lengths.

## Output

```text
[Status stated in the abstract] concept/simulated/silicon/production [Headline number with baseline] yes/no [Abstract <= 100 words] yes/no [Pages] <n>
```

## Reverify each cycle

- The page, abstract and appendix lines in the next call.
