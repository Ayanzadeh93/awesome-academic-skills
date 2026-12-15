---
name: ppsn-writing-style
description: Use when drafting a PPSN paper: a 14-page LNCS body that works for both theorists and empiricists, clear algorithm descriptions, stated budgets and the Springer AI Authorship Policy. Based on the 2026 pages. Does not rewrite prose for you.
---

# PPSN writing style

## What the pages state

- Papers are submitted as PDFs in Springer LNCS style, 14 pages excluding references.
- Review is single-blind: author names need not be hidden.
- Authors are directed to Springer's Code of Conduct and AI Authorship Policy.
- The site welcomes work from rigorously derived mathematical results to carefully crafted empirical studies.
- Supplementary material, if any, should be hosted as a separate document online, for example on Zenodo, and cited appropriately within the paper.

Read on 2026-12-14 from https://ppsn2026.disi.unitn.it/. The pages do not quote the policy, so read Springer's current AI Authorship Policy before submission. In general it concerns who may be listed as an author and how generated content is disclosed, but check the text.

## Write for two audiences

| Reader | Needs |
|---|---|
| Theorist | Precise definitions, the model of the algorithm and the problem, statements with assumptions, proof idea in the body |
| Empiricist | The exact algorithm, parameters, budgets, benchmarks, number of runs, the statistic used |
| Practitioner | When to use the method, when not to, and its cost |

## Algorithm description

Give pseudocode that a reader can implement, with all parameters named and their values listed in one table. State the variation operators, selection, population size, termination and the evaluation budget. If the algorithm is stochastic, say what is random.

## Results

State what the numbers mean. Report the budget in function evaluations or time. Use a table or a plot for the main comparison, and say what the reader should notice.

## Claims

Match the claim to the evidence. A statement that holds on the benchmark set is not a statement about all problems. Say what class of problems the result covers.

## Structure

| Section | Purpose |
|---|---|
| Introduction | Problem, gap, contributions |
| Background | Only what the method needs |
| Method or theory | The algorithm, model or theorem |
| Experiments or proofs | Setup, results, analysis |
| Related work | Nearest approaches |
| Conclusion | Limits and future work |

## Output

```text
[Within 14 pages excluding references] yes/no [Algorithm with all parameters listed] yes/no
[Budget and runs stated] yes/no [Claims scoped to evidence] yes/no
[AI authorship policy read] yes/no
```

## Reverify each cycle

- The submission guidelines and Springer's AI policy.
