---
name: bpm-supplementary
description: Use when deciding what goes in the BPM paper and what goes in linked supplementary material, given a 16-page limit that includes references and appendices and the call's requirement to link artifacts and anonymise supplements. Does not allow extra pages, since the call gives none.
---

# BPM supplementary material

## What the call says

- Submissions cannot exceed 16 pages including references and appendices. There is no separate appendix allowance.
- Supplementary material and code should be anonymised, including hard-coded paths or URLs that may reveal login names or institutions.
- Authors link research artifacts and datasets in the manuscript so that reviewers can find them, for example in a "Data availability" or "Reproducibility" subsection.
- Repositories such as Anonymous GitHub help to anonymise code, and Zenodo and Figshare offer anonymous sharing of artifacts.

Read on 2026-12-14 from https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/. The call text does not say whether reviewers must read linked material, so the body must support the claims.

## Placement table

| Material | Placement |
|---|---|
| Problem, contribution, main result, key evidence | Body |
| Proofs needed to believe the result | Body or the 16-page appendix part, counted in the limit |
| Long proofs, extra definitions | Linked supplement, with a body sentence that says what they show |
| Event logs, generators, scripts, results by dataset | Linked repository |
| Interview protocols, questionnaires, coding schemes | Linked repository, as the call names these artifacts |
| Prototype source and build instructions | Linked repository |

## Rules

1. The 16 pages include everything printed in the PDF. A supplement is not a way to add pages.
2. The body stands alone. A reviewer who does not follow the link should still find the claim supported.
3. Link, don't paste. Use stable anonymous links.
4. Do not use cloud services whose links change. The call calls this undesirable.
5. Make a short manifest in the repository that lists each file and the paper section it supports.

## Anonymity check for the repository

```bash
grep -R -n -i -E 'Surname|University of X|your-lab|github.com/yourname|/home/[a-z]+' . || echo "no identifying string found"
git log --format='%an %ae' 2>/dev/null | sort -u
```

The call asks to scrub hard-coded paths and URLs. Search for them, and remove or anonymise any hit before linking.

## Output

```text
[Total pages incl. references and appendices] <n>/16 [Body supports every scored claim] yes/no
[Supplement anonymised and linked from a named subsection] yes/no
[Manifest with paper-section mapping] yes/no
```

## Reverify each cycle

- The page limit and the supplement rules.
