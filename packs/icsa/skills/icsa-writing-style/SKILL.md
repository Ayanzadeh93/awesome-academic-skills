---
name: icsa-writing-style
description: Use when writing or tightening an ICSA paper in 10 pages of IEEE format with 2 extra for references: a clear architectural claim, double-anonymous prose, IEEE guidelines for AI-generated text and the open-science statement. Does not check the template.
---

# ICSA writing style

## The budget

The 2027 call allows at most 10 pages of main text including figures, tables and appendices, plus 2 pages that contain references only, in IEEE format. Read on 2026-12-10 from the technical papers call.

## A plan for 10 pages

| Part | Pages |
|---|---|
| Introduction, problem, contributions | 1.25 |
| Background and related work | 1 |
| Approach or study design | 2 |
| Results | 2.75 |
| Discussion, threats, open-science statement | 1.75 |
| Conclusion | 0.25 |

This is a plan, not a rule. Appendices count toward the 10 pages.

## Write architecture papers around the decision

State what architectural element is at stake, who makes the decision, and what changes if it goes one way or the other. Name the quality attributes you care about and say how you measure them or why you do not.

## Show the system early

Give a figure of the architecture or the study design on page 2. Label components so a reader can follow the argument without the text. A reader who cannot picture the architecture cannot judge the claim.

## Criteria shape the prose

The call names novelty, relevance, rigor and soundness, verifiability and transparency, and presentation quality. The review instructions also list reproducibility and open science. Write so that each criterion has a place a reviewer can point to: a contribution list for novelty, a threats section for rigor, an availability statement for verifiability.

## Double-anonymous prose

The technical research track is double-anonymous, and non-compliance is desk-rejected without review. Cite your prior work in the third person, remove names from the file and its metadata, and do not link to a personal repository.

## The AI-generated text rule

The call says submissions must follow the IEEE Guidelines for AI-Generated Text. Read that guidance before you submit and disclose in the way it requires. This skill does not restate the IEEE rule, because the call does not quote it.

## Industrial and practitioner studies

Give the context enough to judge transfer: domain, size, age of the system and the team's role. If an NDA limits detail, say what you withheld and why.

## Output

```text
[Body pages] <n>/10 incl. appendices [References] <n>/2
[Architectural claim stated] yes/no [Architecture figure by page 2] yes/no
[Third-person self-citation] yes/no [AI text rule checked] yes/no
```

## Reverify each cycle

- Page limit, anonymity rule and the IEEE AI guidance.
