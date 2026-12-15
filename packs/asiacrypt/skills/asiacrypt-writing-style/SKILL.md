---
name: asiacrypt-writing-style
description: Use when writing or revising an Asiacrypt paper: an introduction a non-expert can follow, a high-level overview of the arguments and techniques, clear motivation, definitions and proofs a committee can verify in a short window, and the structure the call prescribes. Does not rewrite the paper.
---

# Asiacrypt writing style

## What the call asks for

The 2026 paper-submission page prescribes the shape: "Submissions should begin with a title, a short abstract, and a list of keywords, followed by an introduction, a main body, an appendix (if any), and references." Everything before the references counts toward the 28-page limit.

It then states what the introduction must do: "summarize the contributions of the paper at a level understandable for a non-expert reader". Authors are advised "to write their papers clearly and carefully, to provide good motivation for their work, and to give a high-level overview of the arguments and techniques used to obtain the main results". It also warns that "papers are likely to be rejected if the program committee is unable to verify the results within the short review timeframe". Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/papersubmission.php.

## What follows for the writing

| Section | What it must do |
|---|---|
| Abstract | State the primitive or problem, what is new, and the headline security or efficiency claim |
| Introduction | Contributions in plain terms for a reader outside the subarea, with the main theorem or table of results |
| Technical overview | The arguments and techniques at high level, before the full constructions |
| Definitions and model | Exact security notion and assumptions, stated once and used consistently |
| Constructions and proofs | Every step a reviewer needs to check in the available time; move routine calculations to the appendix |
| Related work | Position against the closest prior schemes, with comparison of assumptions and costs |

## Checks before you submit

- State the main theorem within the first two pages.
- For every claimed improvement, give the baseline and the metric in the same sentence.
- Name the model for every security statement (standard, random oracle, generic group, and so on) where the claim is made, not only in the proof.
- If a proof has a hybrid argument or a reduction loss, give the loss in the theorem statement.
- Do not rely on the supplementary material: "The reviewers are not required to read the auxiliary supporting material, and submissions should be intelligible without it."
- Keep notation consistent across the abstract, the introduction and the body.

## Output

```text
[Main theorem within two pages] yes/no [Non-expert paragraph tested on an outside reader] yes/no
[Technical overview before constructions] yes/no [Paper stands without supplementary material] yes/no
```

## Reverify each cycle

- The required structure and the sentence on non-expert readers in the next call.
