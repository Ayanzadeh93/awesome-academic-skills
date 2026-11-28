---
name: iros-submission
description: Use when auditing a IROS manuscript before upload. Checks the live call, the template, and anonymity.
---

# IROS: submission

Say what the robot or the system does. A simulation-only result has to be labeled as simulation. A 1-minute video, at most 10 MB, MPG, MPEG, or MP4, is optional. The 2026 call set the video re-upload at 5 March 2026, 23:59 PST. Confirm the year.

Format: The official IROS template. PDF, English, at most 6 MB, through PaperPlaza. Do not use an unofficial site that reuses the IROS name.

Length: IROS 2026 call: up to 8 pages, US letter, and the count includes references and appendices. There is no paid extra page. This replaced the old 6+2 model.

Anonymity: Double-anonymous. Remove author names and affiliations. The call suggests the LaTeX censor package. Follow the IEEE RAS double-anonymous rules.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://2026.ieee-iros.org/contribute/call-for-papers/
- https://2026.ieee-iros.org/contribute/call-for-papers/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a stored cap from the wrong year | Desk reject or a wasted cycle | Rebuild from the call above |
| A claim this venue does not review | Early reject | Move it to ICRA or the venue named in the topic test |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[IROS submission] ready / blocked / not this stage
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- IROS 2026 call: up to 8 pages, US letter, and the count includes references and appendices. There is no paid extra page. This replaced the old 6+2 model.
- Read the current IEEE RAS review instructions. Do not assume a CVPR one-page PDF.
- Confirm the official poster or session format. Do not copy a board size from another conference.
