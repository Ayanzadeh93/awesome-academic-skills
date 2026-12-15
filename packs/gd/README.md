# GD skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about GD

GD is the International Symposium on Graph Drawing and Network Visualization; the 2026 edition (the 34th) was at Brock University, St. Catharines, Ontario, on 17 to 21 August 2026. It has two tracks that do not compete (Track 1 combinatorial and algorithmic aspects, Track 2 experimental, applied and network visualization aspects) and three contribution types plus a contest: long papers (500 lines), short papers (250 lines), posters (80-line abstract plus the poster as two PDFs) and invited contest contributions (100 lines). The limits count lines with the gd-lipics-v3 class, exclude front matter, acknowledgements, references and appendices, and claims must be fully substantiated, with an unconstrained clearly marked appendix read at the reviewers' discretion. Papers use lightweight double-blind review and posters single-blind review. Proceedings are open-access LIPIcs. The call describes no author response, no artifact evaluation, no talk length and no poster size.

Call: https://graphdrawing.github.io/gd2026/pages/cfp

Stored length: LIPIcs via gd-lipics-v3.cls with line counting. Long 500 lines, short 250, poster abstract 80, contest 100 (excluding front matter, acknowledgements, references, appendices). Papers lightweight double-blind, posters single-blind. 2026 dates (AoE): abstract 6 May, paper 13 May, notification 24 June, poster 8 July, poster notification 22 July, camera-ready 29 July, contest 5 August. Read on 2026-12-15 from the 2026 call.

| Skill | What it does |
|---|---|
| [gd-topic-selection](skills/gd-topic-selection/) | Use when deciding whether a result fits GD, the International Symposium on Graph Drawing and Network Visualization, which of the two tracks to choose and whether it is a long paper, short paper, poster or contest entry. Based on the 2026 call. Does not judge the result. |
| [gd-workflow](skills/gd-workflow/) | Use when planning a GD submission cycle with the 2026 dates as a template: abstract 6 May, paper 13 May, notification 24 June, poster 8 July, camera-ready 29 July, contest 5 August. Builds a backward plan. Does not state next edition's dates. |
| [gd-writing-style](skills/gd-writing-style/) | Use when writing or cutting a GD paper to the line limit: 500 lines for long and 250 for short papers, no et al. in citations, full substantiation of claims, an appendix for overflow and figures that carry the drawing result. Based on the 2026 call. Does not write the paper. |
| [gd-related-work](skills/gd-related-work/) | Use when writing related work for a GD paper: positioning against drawing algorithms, bounds and visualization studies, naming all authors rather than et al., third-person self-citation, and prior publication limits. Based on the 2026 call. Does not search the literature. |
| [gd-experiments](skills/gd-experiments/) | Use when a GD paper rests on experiments or a user study, mostly Track 2: benchmarks, layout quality metrics, tools, cognitive studies, the user-study ethics declaration and honest claims. The call sets no protocol, so this is advice. Does not run the study. |
| [gd-reproducibility](skills/gd-reproducibility/) | Use when making a GD paper verifiable: fully substantiated claims in the text or a marked appendix, defined drawing conventions and measures, datasets and code described, and the AI and user-study declarations. The call has no checklist. Does not run a checker. |
| [gd-supplementary](skills/gd-supplementary/) | Use when deciding where overflow material goes in a GD submission: a clearly marked appendix of unconstrained length read at the reviewers' discretion, no appendix for posters, extra space after acceptance. The call describes no separate supplement upload. Does not state one. |
| [gd-artifact](skills/gd-artifact/) | Use when a GD submission has a tool, library or dataset and you ask whether an artifact track exists. The 2026 call describes none, though Track 2 welcomes tools and libraries, so this covers describing them in the paper and the contest. Does not invent a badge. |
| [gd-submission](skills/gd-submission/) | Use when auditing the final GD PDF: gd-lipics-v3 class, the category macro for track and type, the line limit, an anonymous paper or a poster abstract with names, the AI and user-study declarations, and EasyChair. Reports blockers. Does not edit the paper. |
| [gd-review-process](skills/gd-review-process/) | Use when anticipating GD reviews: lightweight double-blind for papers, single-blind for posters, conflicts declared at submission, separate tracks that do not compete, confidential review with no generative AI for the PC. The call gives no review form. Does not predict scores. |
| [gd-author-response](skills/gd-author-response/) | Use when a GD decision arrives and you ask whether a rebuttal exists. The 2026 call describes no author response, so this covers reading the reviews, the camera-ready, the poster path and what to do after a rejection. Does not invent a response form. |
| [gd-camera-ready](skills/gd-camera-ready/) | Use when preparing the GD camera-ready due 29 July in the 2026 cycle for papers and posters: open-access LIPIcs, extra space after acceptance, authors restored, declarations kept and an on-site presenter. The call states no final page limit. Does not edit the paper. |
| [gd-oral](skills/gd-oral/) | Use when preparing the GD talk: a standard slot for long papers, a shorter one for short papers, on-site presentation by one author, at most four remote presentations requested at submission, and the Best Presentation Award. The call gives no talk length. Does not state a duration. |
| [gd-poster](skills/gd-poster/) | Use when submitting or preparing a GD poster: an 80-line abstract plus the poster as two PDFs, single-blind, due 8 July in the 2026 cycle, late-breaking results that may appear elsewhere, and the Best Poster Award. The call gives no poster size. Does not state one. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/gd/skills/* ~/.claude/skills/
cp -R packs/gd/skills/* ~/.agents/skills/
cp -R packs/gd/skills/* ~/.gemini/config/skills/
```
