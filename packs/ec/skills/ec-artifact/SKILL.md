---
name: ec-artifact
description: Use when preparing a EC review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF.
---

# EC: artifact

No public author URL in the review copy unless the call allows it. Name a license before the paper promises a release. Use the shared datasets skill if the artifact contains data.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://ec26.sigecom.org/call-for-contributions-acm/papers/
- https://ec26.sigecom.org/call-for-contributions-acm/papers/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from WINE | The paper is in the wrong format | Rebuild from the call above |
| A claim EC does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[EC artifact] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- EC 2026 call: the body, excluding the title page and the bibliography, may be up to 18 pages. The title page holds the title, the submission number, and the abstract, and it may hold a table of contents. An appendix of any length is allowed for review only and is not published. Reviewers need not read it.
- EC 2026 decisions were scheduled for 18 May 2026. No rebuttal length is stored. Read the current instructions.
- EC has workshops and posters in some years. Confirm the track. The 18-page rule is for the papers track.
