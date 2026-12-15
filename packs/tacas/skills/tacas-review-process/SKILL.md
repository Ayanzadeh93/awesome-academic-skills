---
name: tacas-review-process
description: Use when you need to understand how a TACAS 2027 paper is reviewed: double-blind scope, conflicts, the author rebuttal, the weight of artifact evaluation for tool papers and desk-rejection triggers. States what the call does not say about reviewers. Does not predict outcomes.
---

# TACAS review process

## What the call states

- Review is double-blind for regular research papers only. For other categories, reviewers may see authors.
- Authors declare conflicts with PC members at submission. The listed sources are family or close friend, PhD advisor or advisee (no time limit), postdoctoral or undergraduate mentor or mentee in the past five years, the same affiliation, involvement in an alleged harassment incident (not required to be reported), a reviewer who owes the author a favour (for example a recent reference letter), and a frequent or recent collaborator within the last five years.
- Falsely declared conflicts risk rejection without consideration of merit. Authors unsure about a conflict are encouraged to contact the PC chairs.
- TACAS uses an author rebuttal phase on 7 to 9 December 2026.
- Not obeying the double-blind policy, or not specifying conflicts, may result in desk rejection.
- For tool and demo papers, artifact evaluation results are considered in the paper's acceptance decision. For research and case-study papers, the artifact does not change acceptance.

Read on 2026-12-14 from https://etaps.org/2027/conferences/tacas/ and https://www.etaps.org/2027/cfp.

## What the call does not state

The text read gives no scoring scale, no number of reviewers per paper, no discussion procedure and no rule on the rebuttal length. Do not assume them. Check the review form in the system.

## Reading a TACAS review

| Reviewer concern | Typical meaning |
|---|---|
| "Not a principled advance" | A research paper looks like an engineering report. Say what is general |
| "Evaluation is weak" | Missing baselines, unclear selection of benchmarks, or only a favourable subset |
| "Tool is not of broad interest" | A tool paper for a niche input without a story for others |
| "Case study lacks a lesson" | The conclusion is not of interest beyond the case |
| "Artifact failed the smoke test" | Packaging problem. For tool papers this reaches the paper decision |

## Timeline to hold open

- 7 to 9 December: rebuttal days.
- 22 December: notification, and for tool papers the AE outcome.
- For tool papers, 9 November smoke-test notification and 28 November to 4 December open artifact rebuttal come first.

## While the paper is under review

The call encourages authors of regular research papers not to put the work on arXiv or similar around two weeks before and after the deadline, since potential reviewers may be subscribed to updates. That is a request, not a ban. Other categories are not covered by the double-blind rule.

## Output

```text
[Category] <type> [Double-blind applies] yes/no
[Conflicts declared per the six sources] yes/no
[Rebuttal days free] 7-9 Dec yes/no [Artifact smoke test ready] yes/no/n.a.
```

## Reverify each cycle

- The scope of double-blind review and the conflict list.
