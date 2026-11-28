---
name: vis-submission
description: Use when auditing a IEEE VIS manuscript before upload. Checks the live call, the template, and anonymity.
---

# IEEE VIS: submission

The claim is that a visual encoding helps a person see something. A model with a chart in the appendix is not a VIS paper. Name the task the reader can do with the picture.

Format: The template named in that year's kit. It is not the CVPR kit and not the SIGGRAPH kit unless the call says so.

Length: No page limit is stored. Open the current VGTC or IEEE VIS author kit before counting pages.

Anonymity: Follow the current double-blind rule. Remove names from the PDF and the metadata.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://ieeevis.org/
- https://ieeevis.org/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a stored cap from the wrong year | Desk reject or a wasted cycle | Rebuild from the call above |
| A claim this venue does not review | Early reject | Move it to CHI or the venue named in the topic test |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[IEEE VIS submission] ready / blocked / not this stage
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current VGTC or IEEE VIS author kit before counting pages.
- Read the current VIS rebuttal or revision rule. Full papers and short papers are different tracks.
- VIS short papers and posters are separate calls. Confirm which one you are writing.
