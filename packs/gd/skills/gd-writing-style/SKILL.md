---
name: gd-writing-style
description: Use when writing or cutting a GD paper to the line limit: 500 lines for long and 250 for short papers, no et al. in citations, full substantiation of claims, an appendix for overflow and figures that carry the drawing result. Based on the 2026 call. Does not write the paper.
---

# GD writing style

## What the call requires

Submissions use the LIPIcs author instructions and the class `gd-lipics-v3.cls`. Limits are 500 lines for long papers, 250 for short papers, 80 for poster abstracts and 100 for contest contributions. The limits exclude front matter, acknowledgements, references and appendices. The class counts lines, and "authors should avoid substantial amounts of text in unnumbered lines". Read on 2026-12-15 from https://graphdrawing.github.io/gd2026/pages/cfp.

## Claims and the appendix

"The claims of long and short papers should be fully substantiated. If this information does not fit within the line limit, the authors should include it in a clearly marked appendix, whose length is not constrained and which the reviewers may read at their own discretion." So the main text must make the claim believable on its own, and the appendix carries the rest. For a poster no appendix is expected.

## Citations

The call encourages avoiding "et al." in favour of naming all surnames. For references with few authors, name all of them. For many authors, write "It is shown that X [#]" or "The authors in [#] show that X" instead of "A et al. [#] show that X".

## Structure

| Part | Content |
|---|---|
| Introduction | The drawing or visualization problem, the drawing convention, the result and where it sits among known bounds |
| Preliminaries | Definitions of the graph class, the drawing style and the quality measures, used once and kept |
| Main result | The theorem or the study, with the proof idea or the study design |
| Evidence | Proof outline, constructions drawn as figures, or the experiment with its metrics |
| Discussion and open problems | What is left, in graph-drawing terms |

## Figures

A drawing paper lives on its figures. Draw the construction or an example layout for every key lemma. Use the same visual encoding throughout. Describe each figure in the caption so it can be read alone. Make figures legible in grayscale.

## Anonymity

Papers are reviewed in a lightweight double-blind mode. Do not put names, affiliations or email addresses in the paper. Own related work may be cited, with supporting text that "maintains anonymity (e.g., using sentences in the third person)".

## Generative AI

If generative AI was used, include a declaration with the `\GAIDecl` macro. It does not count toward the line limit.

## Output

```text
[Lines used] <n>/500 or <n>/250 [Claims substantiated in text or appendix] yes/no
[et al. avoided] yes/no [Third-person self-reference] yes/no [Figures self-contained] yes/no
```

## Reverify each cycle

- The line limits, the class file version and the citation guidance.
