---
name: tacas-writing-style
description: Use when drafting or revising the body of a TACAS paper in any of its four categories: precise claims about soundness and scope, the data availability statement, third-person self-citation for research papers and tool-paper structure. Does not rewrite prose for you.
---

# TACAS writing style

## What the call asks each category to show

The 2027 TACAS page gives each category a content list. Write to it.

- Research paper: a principled advance, "justified", with experimental validation where applicable.
- Case-study paper: the problem and its novelty, a detailed description of the case study and related techniques, the modelling aspects, detailed results of applying formal techniques, and a conclusion of interest beyond TACAS.
- Regular tool paper: the problem and its importance, related work, the techniques and their novelty, the construction of the tool, its unique features, how it is used, and benchmarking including comparisons with other tools and previous versions. For industrial tools, enough detail that others can reproduce key techniques or "tricks".
- Tool demonstration paper: the tool, its usage and why it is interesting. No algorithmic background or thorough evaluation is required.

Read on 2026-12-14 from https://etaps.org/2027/conferences/tacas/.

## Claim hygiene for verification and analysis papers

This is advice for the field, not a rule in the call.

- State the property precisely: soundness, completeness, termination, or a bound. Name the system model it holds for.
- Separate what is proved from what is observed. A benchmark result does not support a universal claim.
- State assumptions at the point of use, such as bounded loops, fixed-width integers or a memory model.
- When a tool may answer "unknown", report how often, and not only how often it is right.
- Give the version of every competing tool and the configuration used.

## Structure that reviewers can scan

| Section | Purpose |
|---|---|
| Introduction | Problem, gap, contribution list with a pointer to each |
| Preliminaries | Only the notation the contribution needs |
| Method or tool | Core technique, then architecture for a tool paper |
| Evaluation | Research questions, benchmarks, setup, results, threats |
| Related work | Position against the nearest approaches |
| Conclusion | What was shown and what remains open |

## Self-citation and anonymity

For regular research papers the call says to refer to prior work in the third person, as prior work by others, and not to include acknowledgments that might identify you. Tool, case-study and demonstration papers are not covered by the double-blind rule. Do not remove information from those papers on the assumption that it is.

## Data availability statement

The call says it is mandatory for all ETAPS conference papers and goes just before the references. It does not count toward the page limit. Write it with the final identifiers, and say where the data, tool or proofs can be found. For artifacts that earn the Available badge, the ETAPS badge page says the DOIs are referenced in this statement.

## Generative AI

The call text read does not state a policy on generative AI. Springer's LNCS author guidelines and the EasyChair form may. Read them before submission, and keep a note of where AI assistance was used in case a disclosure is required.

## Output

```text
[Category] <type> [Contribution list matches category content] yes/no
[Properties stated with model and assumptions] yes/no
[Self-citation in third person for research papers] yes/no
[Data availability statement before references] yes/no
```

## Reverify each cycle

- The category content lists and any AI policy on the call or in the submission system.
