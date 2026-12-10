---
name: ecml-pkdd-writing-style
description: Use when writing or tightening ECML PKDD prose inside 16 pages that include references: contribution framing for ML and data mining readers, anonymous self-reference, the Generative AI declaration, and trimming. Does not check the template.
---

# ECML PKDD writing style

## Sixteen pages hold everything

The 2026 limit is 16 pages in the Springer LNCS format, references included. An appendix is not part of those pages and must be uploaded separately. Reviewers may judge the paper on the 16 pages alone, so the paper must stand without the appendix.

Because references count, a long bibliography costs body space. A typical split is below; it is a plan, not a rule.

| Part | Pages |
|---|---|
| Introduction with contributions | 1.5 |
| Related work | 1 |
| Method | 3.5 |
| Experiments and discussion | 6 |
| Conclusion and ethics | 0.5 |
| References | 3.5 |

## Say what is new in the first page

State the problem, the idea, the evidence and the limit in four sentences. A reader from machine learning and one from data mining should both know why it matters. If the contribution is a benchmark or an analysis rather than a method, say so in the first paragraph.

## Anonymity in the sentences

- Cite your own work like anyone else's: "Smith et al. [4] showed", never "our previous work".
- Do not name your institution's data source if a neutral description works; the call allows naming it when it is essential.
- Leave the author block blank. Do not use dummy names.
- Do not cite your own arXiv preprint of this paper.

## The declaration about generative AI

The call asks authors to declare whether they used generative AI for writing, and to what extent, in an appropriate section of the paper. Write it plainly and early enough that the paper does not look as if it hides it.

```text
Use of generative AI. A language model was used to correct grammar in
Sections 1 and 6. It did not produce text, results or citations. The authors
checked every edit and take responsibility for the paper.
```

The sentence above shows a form, not your facts.

## Trim for the limit without tricks

The call treats smaller margins, smaller fonts and negative vertical space as over-length. Cut instead: merge related baselines into one table, move derivations to the appendix, and delete a figure that repeats a table.

## Output

```text
[Claim stated by page 1] yes/no
[Pages] body <n>, references <n>, total <n>/16
[Self-reference] neutral: yes/no
[AI declaration] section <n> / none needed
```

## Reverify each cycle

- Page limit and what counts toward it, the AI wording, and the anonymity rules.
