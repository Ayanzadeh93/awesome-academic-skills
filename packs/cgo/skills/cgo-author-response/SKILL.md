---
name: cgo-author-response
description: Use when writing a CGO author rebuttal in R1 or R2, answering an invitation to revise, or handling the artifact clarification and response periods. Triage reviews, answer with evidence from the submission and avoid unallowed promises. Does not state a rebuttal length, which the call does not give.
---

# CGO author response

## Channels the call describes

| Channel | When | Rules the call gives |
|---|---|---|
| Paper rebuttal, R1 | 21 to 23 July 2026 | A rebuttal period exists. The pages read give no length or format |
| Paper rebuttal, R2 | 27 to 29 October 2026 | Same |
| Revision after R1 | Invited papers go to R2 | Authors receive a list of revisions to act on. The same reviewers are asked to assess the revision |
| Artifact clarification | R1: 5 to 9 Oct 2026. R2: 10 to 12 Dec 2026 | Authors and evaluators communicate anonymously to solve technical difficulties |
| Artifact author response | After evaluation | Address concerns, respond to reviews and optionally list updates to the artifact or appendix before camera-ready |

Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers and https://2027.cgo.org/track/cgo-2027-artifact-evaluation. The call does not say whether new experiments may be included in a paper rebuttal. Read the HotCRP instructions and do not assume they are welcome.

## Triage

| Label | Treatment |
|---|---|
| Misreading | Quote the passage and give the location |
| Missing detail | Supply it briefly and say where the revision puts it |
| Missing evidence | Point to the supplementary file or an appendix result if it exists. Otherwise say what cannot be shown |
| Valid criticism | Concede and say what changes |
| Taste | One sentence of reasoning |

## Structure

```text
We thank the reviewers. Decision-relevant points first.
R1: <point> -> <answer with section, figure or table reference>
R2: ...
Minor points: <one line each>
```

## For an invited revision

Treat the list of revisions as the contract. Build a table of each item and the change, with page and line. If you cannot comply with an item, say why. The call says every effort is made to use the same reviewers, so they will check each item.

## Artifact exchanges

Answer clarification questions precisely, with the exact command or file, and in the anonymous channel. Do not reveal identity beyond what the single-blind artifact process already allows. Keep the environment available during the evaluation period.

## Rules of thumb

- Lead with the point most likely to change a score.
- Do not promise results you do not have.
- A tool paper's rebuttal should align with what artifact evaluators found.
- Declined conflicts or reviewer assignment issues go to the PC chairs, not into the rebuttal.

## Output

```text
[Channel] <paper rebuttal / revision / artifact> [Points listed] <n> [Answered with a reference] <n>/<n>
[Revision table complete] yes/no/n.a. [New material included] none / <what>
```

## Reverify each cycle

- Rebuttal periods and what the system allows.
