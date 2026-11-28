---
name: aaai-submission
description: Use when auditing a AAAI PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper.
---

# AAAI: submission

An AI claim: a method, a result, or a system that an AAAI reviewer can judge. AAAI-27 limits an author to 10 technical-track submissions combined, excluding the AI Alignment and AI for Social Impact tracks. Authors may not be added after submission. A reproducibility checklist from the kit is uploaded separately.

Format: The AAAI-27 author kit, two-column camera-ready style, Type 1 or TrueType fonts. The submission option of the style file hides names.

Length: AAAI-27 instructions: the main PDF may have up to 9 pages, and pages 8 and 9 are only for references. That is 7 pages of content. Ethical statements, if included, sit inside the 7. US Letter, two columns.

Anonymity: Double-anonymous. Remove author and affiliation information. Omit acknowledgements. The OpenReview abstract must not change substantially after the abstract deadline. The chairs may reject without review if it does.

Count pages in a viewer. A text extraction cannot see the cap.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://aaai.org/conference/aaai/aaai-27/submission-instructions/
- https://aaai.org/conference/aaai/aaai-27/submission-instructions/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from IJCAI | The paper is in the wrong format | Rebuild from the call above |
| A claim AAAI does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[AAAI submission] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- AAAI-27 instructions: the main PDF may have up to 9 pages, and pages 8 and 9 are only for references. That is 7 pages of content. Ethical statements, if included, sit inside the 7. US Letter, two columns.
- Read the current AAAI author-response rule. Do not import a CVPR one-page PDF.
- Confirm the AAAI poster or demonstration instructions. Do not reuse a CVPR board.
