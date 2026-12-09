---
name: ecml-pkdd-supplementary
description: Use when deciding what goes in an ECML PKDD appendix and additional materials: the separate appendix upload, the 10 MB allowance, what must stay inside the 16 pages, and anonymity of files. Does not shorten the main paper for you.
---

# ECML PKDD supplementary

## The 2026 rules

- The paper is at most 16 pages including references, in the Springer LNCS format.
- If there is an appendix, "ensure it is submitted separately from your paper", which itself must obey the 16-page limit.
- Up to 10 MB of additional material (proofs, audio, images, video, data, source code) may be uploaded with the submission.
- Reviewers and the programme committee may judge the paper solely on its 16 pages, so the paper must be self-contained. Looking at extra material is at the reviewers' discretion.

Because the appendix is a separate file, do not rely on page references from the body into it for anything a reviewer needs to believe.

## What must stay in the body

- The definition of the method and every assumption it needs.
- The headline results table and the baselines it compares against.
- The evidence for each claimed contribution.
- The limitations that change how a result should be read.

## What can move out

| Material | Where |
|---|---|
| Full proofs, with a proof sketch in the body | Appendix |
| Extra ablations and per-dataset tables | Appendix |
| Hyperparameter search spaces | Appendix |
| Larger figures, examples, extra datasets | Appendix |
| Code, data, scripts | Additional material or an anonymous link |

## Making an appendix reviewers can use

Start with a table of contents, number sections to match the body, and open each appendix with one sentence saying which claim it supports. Keep it short; an appendix of forty pages is rarely read.

## Anonymity in files

- Strip author names from PDF metadata and from file names.
- Remove comments, tracked changes and embedded fonts that carry identity.
- Check videos for faces, voices and lab logos.
- Do not link personal repositories. The call encourages anonymous repositories, such as an anonymous GitHub account or a folder service.

```bash
for f in paper.pdf appendix.pdf; do pdfinfo "$f" | grep -E '^(Author|Title|Creator)'; done
unzip -l extra.zip | awk '{print $4}'
du -h extra.zip
```

## After acceptance

The camera-ready version restores authors and acknowledgements. If you want the appendix archived, add it to the permanent repository with a DOI rather than relying on the conference copy.

## Output

```text
[Body self-contained] yes/no
[Appendix] separate file, <n> pages
[Additional material] <n> MB of 10 MB
[Anonymity of files] clean or <hits>
```

## Reverify each cycle

- Appendix handling, the size allowance and the 16-page rule.
