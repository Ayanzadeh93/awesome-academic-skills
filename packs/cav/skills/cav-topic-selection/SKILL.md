---
name: cav-topic-selection
description: Use when deciding whether a paper belongs at CAV rather than TACAS, PLDI, and FMCAD. Tests the claim against what CAV reviews. Does not audit the PDF.
---

# CAV: topic selection

Use this before a draft exists. The PDF audit is `cav-submission`.

The claim is computer-aided verification of hardware or software. A tool paper is a different track and is not anonymized. Artifact evaluation is invited after acceptance and is not required.

If the claim fails, name the other venue and stop.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- http://conferences.i-cav.org/2026/cfp/
- http://conferences.i-cav.org/2026/cfp/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from TACAS | The paper is in the wrong format | Rebuild from the call above |
| A claim CAV does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[CAV topic-selection] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- CAV 2026 call: regular papers 18 pages maximum, LNCS, anonymized. The limit excludes references and appendices. Short tool papers, short application papers, and industrial reports are 10 pages maximum. Tool papers and industrial reports are not anonymized. Reviewers need not read the appendix. Camera-ready regular papers may go to 20 pages, excluding bibliography and the data-availability statement.
- CAV 2026 listed an author response from 30 March to 2 April 2026. Confirm the year. It is not a CVPR one-page PDF.
- No poster size is stored. Confirm the session type.
