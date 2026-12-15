---
name: disc-review-process
description: Use when anticipating DISC reviews: relaxed double-blind, conflict-of-interest definition, reviewer confidentiality and the ban on uploading submissions to LLMs, the authors-as-reviewers expectation and final decisions. The call states no review form. Does not predict scores.
---

# DISC review process

## What the 2026 call states

- Review is a "relaxed implementation of double-blind peer review". The purpose is to help PC members and external reviewers form an initial judgment without bias, "not to make it impossible for them to discover the authors if they were to try".
- Authors are free to post to arXiv and give talks as usual.
- Conflicts of interest are limited to the list in the call: family or close friend; advisor or advisee with no time limit; postdoc or undergraduate mentor or mentee within five years; same affiliation; a person involved in an alleged harassment incident; frequent collaborators or co-authors within two years.
- "When requested by the program committee, each author of the submitted paper(s) is expected to prepare a professional review of a non-conflicted DISC 2026 submission."
- Reviewers must keep submissions confidential and may not upload them, or related information, to any system that does not promise confidentiality, "including LLMs or other generative AI tools". They are accountable for their reviews.
- After the rebuttal phase, "all accept/reject decisions made by the program committee are final".

Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/.

## What the call does not state

The pages describe no scoring scale, number of reviews per paper, review form, discussion procedure or rubric. Do not assume them.

## What reviewers can be expected to look for

The call says the paper should motivate the problem, discuss prior work, state contributions precisely and outline the technical ideas, with full proofs. A reasonable reading is that reviewers check:

| Question | Where it is answered |
|---|---|
| Is the problem important and is the model sensible? | Introduction and model |
| Is the result new against prior work? | Related work and the gap statement |
| Are the contributions stated exactly? | Contribution list and theorems |
| Is the technical idea clear? | Technical overview in the first 15 pages |
| Are the proofs complete and correct? | Full proofs after page 15 |

This table is advice drawn from the call's submission paragraph, not a published rubric.

## Prompt injection

The call warns that AI tools "may be susceptible to hidden prompt injections embedded in submissions". Do not hide text in the PDF that addresses reviewers or models. It does not help and the policy treats it as a risk.

## Contacts

Process and fairness questions go to the PC chair named in the call, or to the SafeTOC representative for DISC.

## Output

```text
[Conflicts declared against the call's list] yes/no [Time reserved to review] yes/no
[No hidden text in the PDF] yes/no
```

## Reverify each cycle

- The conflict list, the reviewing expectation and the blind policy.
