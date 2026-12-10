---
name: icst-writing-style
description: Use when writing or tightening an ICST paper in 10 pages of IEEE two-column format with 2 extra pages of references: a clear fault or property, concrete subjects, third-person self-citation, and the generative AI disclosure. Does not check the template.
---

# ICST writing style

## The budget

Full research papers use the two-column IEEE conference publication format, with the letter-format template and the conference option, and must not exceed 10 pages including all text, figures, tables and appendices. Two additional pages containing only references are permitted. The research track accepts full papers only. Read on 2026-12-10 from the 2027 call.

## A plan for 10 pages

| Part | Pages |
|---|---|
| Introduction, problem, contributions | 1.25 |
| Background and related work | 1 |
| Approach | 2.25 |
| Evaluation design, subjects, baselines | 1.5 |
| Results and analysis | 2.5 |
| Threats to validity, discussion, conclusion | 1.5 |

This is a plan, not a rule. Appendices count toward the 10 pages, so there is no room to hide material in them.

## Write testing papers around a falsifiable claim

State what you test, on what subjects, and what a fault or a failure looks like. For a technique, name the baseline and the metric, for example faults found, coverage, mutation score or time to detection. For an empirical study, state the research questions and how each is answered. For a replication, state what is kept and what changes.

## Show concrete evidence early

Open with a small example of the problem, such as a failing test or a bug, then say how your work addresses it. A reader should be able to picture the subject systems before the results.

## Double-blind prose

The call requires names to be omitted and prior work to be cited in the third person. Do not name your tool in a way that identifies a lab, and keep acknowledgements out of the submitted file. All artifacts must be anonymised too.

## The generative AI disclosure

The call permits generative AI help but requires a disclosure of AI-generated content, including text, figures, images and code, in an anonymised acknowledgments statement that names the tools, the affected sections and the extent of use. Routine spelling, grammar and language editing need not be disclosed. Authors must verify that every reference exists, has accurate bibliographic details and supports the cited claim, because submissions undergo reference screening.

## Threats to validity

Give internal, external, construct and conclusion threats a short, honest paragraph each, tied to your subjects and metrics.

## Output

```text
[Body pages] <n>/10 including appendices [References] <n>/2
[Falsifiable claim stated] yes/no [Subjects and baselines named] yes/no
[Third-person self-citation] yes/no [AI disclosure written] yes/no/not needed
```

## Reverify each cycle

- Page limit, template option and the generative AI policy.
