---
name: cgo-review-process
description: Use when you need to know how a CGO paper is reviewed: two rounds, double-blind review, program committee plus outside referees, conditional acceptance, invited revisions and distinguished paper awards. States what the call does not say. Does not predict outcomes.
---

# CGO review process

## What the 2027 call states

- Two submission rounds per year, following ASPLOS and OOPSLA. Papers in R1 can be directly accepted, conditionally accepted, rejected or invited to submit a revised version to R2.
- Papers rejected in R1 may not be submitted to R2. For invited revisions, authors get a list of revisions to act on, and the same reviewers, and possibly additional ones, assess whether the revision is satisfactory. If so, the paper is accepted.
- If a revised paper is rejected, a further revised version in a later round is treated as a new submission.
- Conditional acceptance is subject to specific reviewer requirements, including passing artifact evaluation for standard and practical experience papers. Tool papers must pass AE for final acceptance.
- Double-blind review by the program committee, assisted by outside referees.
- An author rebuttal period in each round.
- Conflicts must be declared. A paper with an undeclared conflict that causes a problem, or with false conflicts declared to game the review system, may be rejected.
- Up to 10% of accepted papers are designated Distinguished Papers, open to regular and tool papers.

Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

## What the call does not state

The text read gives no scoring scale, number of reviews per paper or rebuttal length. Do not assume them. Check HotCRP.

## Selection criteria by type

| Type | Reviewers look for |
|---|---|
| Standard | Original contribution to code generation and optimization with sound evaluation |
| Tool | Originality, usability, documentation, availability, benchmark repository, foundations and a functional artifact |
| Practical | Originality of the experience, insight, applicability beyond the system |

## Typical concerns

| Concern | Meaning |
|---|---|
| "Not self-contained" | The argument needs the supplementary appendix |
| "Weak baseline" | Compared with a poorly configured compiler |
| "Overheads missing" | Compile time or memory cost not reported |
| "Tool not available" | A tool paper without public access or documentation |
| "Insight unclear" | A practical paper without applicable conclusions |

## While waiting

Keep the supplement and any anonymous links reachable. Block the rebuttal days of your round.

## Output

```text
[Round] R1 / R2 / R1-revision [Type criteria checked against the paper] yes/no
[Rebuttal days free] yes/no [Conflicts declared accurately] yes/no
```

## Reverify each cycle

- The round rules and conditional acceptance wording.
