---
name: rss-camera-ready
description: Use after acceptance at RSS to restore names and apply only the edits the response promised.
---

# RSS: camera ready

Add a page only if this year's instructions give one. Rebuild from an unmodified template.

Stored note: The standing RSS author page says RSS 2025 had no page-length requirement. Papers have often been about 8 pages. A 15-page paper is not an automatic reject, but the length has to be necessary. Confirm the current year. Do not treat 8 as a cap.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://roboticsconference.org/information/authorinfo
- https://roboticsconference.org/information/authorinfo

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a stored cap from the wrong year | Desk reject or a wasted cycle | Rebuild from the call above |
| A claim this venue does not review | Early reject | Move it to ICRA or the venue named in the topic test |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[RSS camera-ready] ready / blocked / not this stage
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- The standing RSS author page says RSS 2025 had no page-length requirement. Papers have often been about 8 pages. A 15-page paper is not an automatic reject, but the length has to be necessary. Confirm the current year. Do not treat 8 as a cap.
- Read the current RSS rebuttal or discussion rule. Do not import a CVPR PDF.
- Demos are a track, not a poster pasted from the paper. Confirm the current demo format.
