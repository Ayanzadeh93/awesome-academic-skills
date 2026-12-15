---
name: dsn-related-work
description: Use when writing related work for a DSN submission under double-blind rules: citing your own work in the third person without omitting it, how to cite a concurrent submission, anonymous references, and arXiv postings with a different title. Does not search the literature.
---

# DSN related work

## What the 2027 call states

Authors "must make a good-faith effort to anonymize their papers" and "should always refer to their own related work in the third person". Anonymization must not hurt the review: "omitting published references or anonymizing them for the purposes of a double-blind process can significantly hurt the review process", so only "non-destructive anonymization is required". System names may stay if a reviewer needs them to evaluate the work. Read on 2026-12-15 from https://dsn2027-berlin.github.io/call-for-contributions/.

For a concurrent submission, the call gives this form: cite "Closely related work describes a microkernel implementation [Anonymous 2025]" with the entry "[Anonymous 2025] Under submission. Details omitted for double-blind reviewing." This is also how to handle an extended version available online. If you cite anonymous work you must also send the deanonymized reference to the PC chair in a separate email.

## Preprints and talks

Posting on arXiv or a similar site is "within the authors' rights", but authors "should use a different title than the submission and they should avoid specifying that the work is under submission to DSN", and there must be no old versions with the same title. Presentations in small meetings or seminars are allowed. Discussing the work with program committee members is unacceptable.

## What to cover

| Item | Why |
|---|---|
| Fault and attack models of prior work | Dependability results depend on them |
| Evaluation methodology of prior work (injection, field data, benchmark) | Comparisons must be like for like |
| Prior tools, for tool papers | Shows the gap |
| Your own earlier papers, in the third person | Reviewers need the context |

## Pitfalls

- "Our previous work" or a footnote revealing a grant or lab.
- Deleting your own reference. The call says not to.
- Renaming a well-known system to hide it. The call gives .NET as an example not to anonymize.

## Output

```text
[Own work cited in third person] yes/no [Concurrent submission cited in the call's form] yes/no/n.a.
[arXiv title differs and does not name DSN] yes/no/n.a. [Models of prior work compared] yes/no
```

## Reverify each cycle

- The anonymization rules and the preprint paragraph.
