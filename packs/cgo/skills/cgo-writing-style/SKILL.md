---
name: cgo-writing-style
description: Use when drafting a CGO paper: the 11-page limit, a self-contained body, third-person self-citation, black-and-white readable plots, line numbers and the call's statement that authors are responsible for all text, figures, data and references. Does not rewrite prose for you.
---

# CGO writing style

## What the call asks of the text

- Up to 11 pages of text, excluding bibliography, in ACM SIGPLAN format. The paper must be self-contained without the appendix.
- Double-blind: remove author names and hints of identity. Do not omit references to anonymise. Discuss prior work in the third person, as if extending someone else's research. A paper is not penalised if the authors are still guessable after a concerted effort.
- Format for black-and-white printers, especially plots and graphs. Labels readable without a magnifying glass. Number the pages and add line numbers with `\documentclass[sigplan,screen,review,anonymous]{acmart}`.
- English, letter-size paper.
- Authors are responsible for all text, figures, data and references. ACM no longer requires disclosure of AI use, and submissions with fabricated, hallucinated or materially inaccurate data or references, or other integrity violations, may be desk-rejected or rejected, and published papers may be retracted.

Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

## Structure for a compiler or code-generation paper

| Section | Purpose |
|---|---|
| Introduction | The problem, the missed opportunity, the idea, contributions and headline numbers |
| Motivation | A small example that shows the gap, with real code or IR |
| Design | The analysis, transformation or code generation, with the key algorithm |
| Implementation | The compiler or runtime, where it plugs in, engineering effort |
| Evaluation | Benchmarks, platforms, baselines, results, overhead |
| Related work | The nearest compilers and techniques |
| Conclusion | Limits and what remains |

## Writing for tool and practical papers

- Tool: frame the problem and why it matters, how the tool works, its evaluation, and, if possible, case studies of what improves with it. The call asks for documentation on a web site.
- Practical: say where the novelty comes from, such as applying a known technique to a new system, implementing an analysis in a unique way, or drawing new conclusions, and what a reader can apply elsewhere.

## Figures and code

Use patterns and markers, not only colour. Use code listings in a readable monospaced font and short IR snippets, with line numbers that the text can cite.

## Third person example

The call's example is "In previous work [1,2], Smith presented a new branch predictor… In this paper, we extend their work by…", with the references listed under their real names.

## AI assistance

Disclosure is not required by ACM now, but responsibility is. Verify every reference and number yourself.

## Output

```text
[Self-contained within 11 pages] yes/no [Own work in third person] yes/no
[Plots readable in black and white] yes/no [Line numbers on] yes/no
[Every reference and number verified by an author] yes/no
```

## Reverify each cycle

- The ACM AI policy text and the formatting options on the live call.
