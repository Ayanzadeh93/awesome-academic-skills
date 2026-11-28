---
name: acmmm-topic-selection
description: Use when deciding whether a paper belongs at ACM Multimedia rather than CVPR, SIGGRAPH, and ICME. Tests the claim against what ACM Multimedia reviews. Does not audit the PDF.
---

# ACM Multimedia: topic selection

Use this before a draft exists. The PDF audit is `acmmm-submission`.

The claim is about multimedia: image, video, audio, or a multimodal system, not a vision-only detection paper that belongs at CVPR. Out-of-scope papers may be desk-rejected. Tracks do not transfer. A dataset paper needs the dataset link available for review.

If the claim fails, name the other venue and stop.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://2026.acmmm.org/site/author-instructions.html
- https://www.acm.org/publications/proceedings-template

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from CVPR | The paper is in the wrong format | Rebuild from the call above |
| A claim ACM Multimedia does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[ACM Multimedia topic-selection] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- ACM Multimedia 2026 main technical track: up to 8 pages plus 2 pages for references, in the traditional ACM double-column template. Dataset papers on that site are 6 pages plus 2 for references. Other tracks differ. Confirm the track.
- The 2026 dataset-track page listed a rebuttal. Main-track response rules are on that track's call. Do not assume they match.
- Demo and video papers on the 2026 page are 2 pages. Do not print a poster unless that track assigned one.
