---
name: ecai-author-response
description: Use when drafting an ECAI author response in the 2027 response period after Phase 1: triage, correcting misreadings, answering reviewer questions, and keeping within what the call allows. Does not invent a length limit or new results.
---

# ECAI author response

## What the call gives you

Papers that pass Phase 1 on 2027-06-11 get a response period from 2027-06-26 to 2027-06-30, AoE. The response is "concise", and meant to clarify misunderstandings and answer reviewer questions. The call says it is not a venue for introducing substantial new results.

Papers rejected in Phase 1 get no response. The 2027 call does not state a character or word limit. Do not guess one. Read the submission site when the period opens, and write short anyway.

## Triage first

Read every review twice. List each point and mark it:

| Type | Treatment |
|---|---|
| Misreading | Point to the sentence, equation or table, in one or two lines |
| Missing detail | Supply it in the response, and promise to add it to the paper |
| Fair weakness | Concede it and say what the paper will state |
| Out-of-scope request | Say why it is beyond this paper, and what the paper does instead |
| Factual error by the reviewer | Correct it politely with evidence |

## Order by effect

Start with the points that decide the outcome, shared across reviewers. Put the answer in the first sentence of each item.

```text
Shared concerns
(1) Baseline B was tuned less (R1, R3): the search spaces are in Table 4; both
    methods used 50 trials. We will move the table into the main text.
(2) Assumption in Thm 2 (R2): it holds when ...; we will say so in Sec. 3.

R1
Q1. <question> -> <answer>.
```

The block shows structure with invented content.

## New experiments

A small check that answers a reviewer question is fine if it can be done in the window. Describe it in a sentence and report one number. Do not present a new method or a new benchmark. Do not promise results you have not seen.

## Anonymity

The response is part of a double-blind process. Do not name yourself, link a personal repository or hint at who you are.

## Tone

Thank briefly. Do not argue about the reviewer's competence. Concede honestly. Reviewers read many responses.

## After

The final notification comes on 2027-07-16. Write the list of promised changes now, so the camera-ready can follow it.

## Output

```text
[Reviews triaged] <n points> [Shared concerns first] yes/no
[New results] <n small checks> [Identity leaked] no
[Promised changes] <list>
```

## Reverify each cycle

- Response dates, any length limit stated on the site and the no-new-results rule.
