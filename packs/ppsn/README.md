# PPSN skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about PPSN

PPSN is the International Conference on Parallel Problem Solving From Nature, a biannual forum on natural models, iterative optimization heuristics and their links to machine learning and other AI approaches. The 2026 edition (the 19th) was held in Trento on 29 August to 2 September 2026. Papers are at most 14 pages excluding references in Springer LNCS style, review is single-blind so author names need not be hidden, and supplementary material is suggested to be hosted separately (for example on Zenodo) and cited. All accepted papers are presented in poster sessions in DIN A0 portrait format, and the proceedings appeared in LNCS volumes 16985 to 16989. Only the 2026 pages were read, which describe no author response, artifact evaluation, review criteria, awards or camera-ready page limit.

Call: https://ppsn2026.disi.unitn.it/

Stored length: 14 pages excluding references, Springer LNCS, single-blind, all accepted papers presented as DIN A0 portrait posters. 2026 dates (AoE): paper 18 April (extended from 28 March), reviews due 20 May, notification 27 May, camera-ready 12 June. Read on 2026-12-14 from the 2026 site.

| Skill | What it does |
|---|---|
| [ppsn-topic-selection](skills/ppsn-topic-selection/) | Use when deciding whether a result fits PPSN and how to frame it, from rigorous mathematical results to empirical studies on iterative optimization heuristics and their links to machine learning. Based on the 2026 pages. Does not judge whether the idea is good. |
| [ppsn-workflow](skills/ppsn-workflow/) | Use when planning a PPSN submission cycle with the 2026 dates as a template: paper 18 April after an extension from 28 March, reviews due 20 May, notification 27 May, camera-ready 12 June. Builds a backward plan. Does not state next edition's dates. |
| [ppsn-writing-style](skills/ppsn-writing-style/) | Use when drafting a PPSN paper: a 14-page LNCS body that works for both theorists and empiricists, clear algorithm descriptions, stated budgets and the Springer AI Authorship Policy. Based on the 2026 pages. Does not rewrite prose for you. |
| [ppsn-related-work](skills/ppsn-related-work/) | Use when writing or auditing the related work of a PPSN paper across evolutionary computation, heuristics, theory, benchmarking and machine learning, with fair attribution of algorithm variants. Does not claim a complete survey. |
| [ppsn-experiments](skills/ppsn-experiments/) | Use when designing or auditing the empirical study of a PPSN paper: benchmark suites, budgets, repeated runs with seeds, statistical tests, parameter tuning fairness, performance profiles and anytime behaviour. Does not run experiments. |
| [ppsn-reproducibility](skills/ppsn-reproducibility/) | Use when making a PPSN result reproducible: code, configurations, seeds and raw results hosted separately, for example on Zenodo, and cited in the paper, as the site suggests for supplementary material. The pages read describe no artifact-evaluation process. Does not promise a badge. |
| [ppsn-supplementary](skills/ppsn-supplementary/) | Use when deciding what stays in the 14-page PPSN paper and what goes in a separately hosted supplementary document, as the 2026 site suggests, for example on Zenodo. The pages read give no appendix allowance. Does not allow extra pages. |
| [ppsn-artifact](skills/ppsn-artifact/) | Use when packaging code and data for a PPSN paper. The 2026 pages describe no artifact evaluation, so this covers an archive cited in the paper, a README and a version tag. Does not claim a badge or evaluation. |
| [ppsn-submission](skills/ppsn-submission/) | Use when auditing the final PPSN PDF: Springer LNCS, 14 pages excluding references, single-blind so names stay, a clean reference list, a cited supplement and awareness of the Springer AI Authorship Policy. Reports blockers. Does not edit the paper. |
| [ppsn-review-process](skills/ppsn-review-process/) | Use when you need to know how a PPSN paper is reviewed: single-blind review, the 2026 timeline for reviews and notification, and what the site does not say about criteria, reviewer numbers and rebuttal. Does not predict outcomes. |
| [ppsn-author-response](skills/ppsn-author-response/) | Use when a PPSN decision arrives and you ask whether a rebuttal exists. The 2026 pages describe no author response, so this covers reading the reviews, preparing the camera-ready and planning the poster. Does not invent a response form. |
| [ppsn-camera-ready](skills/ppsn-camera-ready/) | Use when preparing the PPSN camera-ready due 12 June in the 2026 cycle: Springer LNCS volumes, the licence-to-publish rules on preprints and the Version of Record link, the poster requirement and registration. Does not state a camera-ready page limit, which the pages read do not give. |
| [ppsn-oral](skills/ppsn-oral/) | Use when you expect to give an oral talk for a PPSN paper. The 2026 site says all accepted papers are presented in poster sessions, so this covers the short spoken pitch at the poster, tutorials and workshops that do have talks. Does not invent an oral track. |
| [ppsn-poster](skills/ppsn-poster/) | Use when designing the PPSN poster, the main way every accepted paper is presented: DIN A0 portrait, one claim, an algorithm picture, a convergence or performance plot, a QR code to the archive and a spoken tour. Based on the 2026 instructions. Does not assume other dimensions. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/ppsn/skills/* ~/.claude/skills/
cp -R packs/ppsn/skills/* ~/.agents/skills/
cp -R packs/ppsn/skills/* ~/.gemini/config/skills/
```
