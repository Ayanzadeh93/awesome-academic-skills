---
name: tacas-workflow
description: Use when planning the TACAS 2027 cycle from the 15 October 2026 paper deadline through rebuttal, notification and the January final version, including the mandatory tool artifact two weeks after submission. Builds a dated plan from the firm deadlines. Does not extend any deadline.
---

# TACAS workflow

## Dates the call states

All dates are Anywhere on Earth, and the call says deadlines are firm and will not be extended. Read on 2026-12-14 from https://www.etaps.org/2027/cfp and https://etaps.org/2027/conferences/ae-tacas/.

| Step | Date |
|---|---|
| Paper submission | Thu 15 Oct 2026 |
| Mandatory artifact, tool and demo papers | Thu 29 Oct 2026 |
| Smoke-test notification, tool and demo artifacts | 9 Nov 2026 |
| Artifact open rebuttal, tool and demo papers | 28 Nov to 4 Dec 2026 |
| Paper rebuttal | 7 to 9 Dec 2026 |
| Paper notification and mandatory-artifact notification | Tue 22 Dec 2026 |
| Voluntary artifacts, research and case-study papers | Mon 11 Jan 2027 |
| Final version | Mon 25 Jan 2027 |
| Voluntary artifact notification | Thu 11 Feb 2027 |
| Main conference | 12 to 15 Apr 2027, Copenhagen |

## Backward plan from 15 October

| Weeks before | Work |
|---|---|
| 10 | Freeze the claims and the category. Decide the benchmark set and the baselines |
| 8 | Run the full experiments once. Fix the tool version that the paper reports |
| 6 | Full draft in `llncs.cls`. Write the data availability statement as a placeholder |
| 4 | Related work, limitations, internal review. Start the artifact README in parallel |
| 2 | Anonymity sweep for a research paper. Declare conflicts of interest. Build the artifact on a clean machine |
| 1 | Submission audit with `tacas-submission` |
| 0 | Submit through EasyChair |
| +2 weeks | Tool and demo papers: artifact due, so the artifact must already be built |

## If you submit a tool paper

The artifact is due two weeks after the paper, and the call says it is evaluated and considered in the acceptance decision. Treat the artifact as part of the submission. A paper deadline with an unbuilt artifact leaves 14 days for packaging, and the smoke test follows on 9 November.

## If you submit a research or case-study paper

The artifact is optional and reviewed only after acceptance. Do not let it delay the paper. After notification you have until 11 January to decide.

## During review

Keep the experiment environment intact until at least the end of the rebuttal on 9 December. Block time on 7 to 9 December. If you have a tool paper, also block 28 November to 4 December for the artifact discussion.

## After notification

Plan the final version for 25 January and the voluntary artifact, if any, for 11 January. Book travel with the knowledge that one author must attend.

## Output

```text
[Category] <type> [Paper submitted] <date>
[Artifact due] 29 Oct 2026 / after acceptance / none
[Rebuttal days blocked] 7-9 Dec: yes/no [Final version due] 25 Jan 2027
```

## Reverify each cycle

- Every date above, and whether the call has changed the artifact schedule.
