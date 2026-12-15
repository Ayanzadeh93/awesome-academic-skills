# SAT skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about SAT

SAT is the International Conference on Theory and Applications of Satisfiability Testing, held in 2026 in Lisbon as part of FLoC 2026. It has three categories: long papers of 9 to 15 pages, short papers of at most 8 and tool papers of at most 8, all excluding references and appendices, in LIPIcs format. Review is single-blind. The call says reviewers are not required to read appendices, allows a single-file supplement consulted at reviewers' discretion, and expects a tool paper to come with a publicly available artifact and manual. There is a rebuttal phase but the call gives no format. It adopts the AAAI generative-AI policy. Only the 2026 call was read, with revised dates shown on the page, and it describes no artifact-evaluation track, camera-ready page limit or talk length.

Call: https://satisfiability.org/SAT26/pages/cfp

Stored length: Long 9-15 pages, short up to 8, tool up to 8, excluding references and appendices; LIPIcs; single-blind; supplement as one tar.gz, tgz, gz or zip file. 2026 dates: abstract 2 March, paper 10 March, rebuttal 13-18 April, notification 30 April, camera-ready 14 May (AoE). Read on 2026-12-14 from the 2026 call.

| Skill | What it does |
|---|---|
| [sat-topic-selection](skills/sat-topic-selection/) | Use when deciding whether a result fits SAT and which of its three categories, long, short or tool paper, to choose, including the out-of-scope rule for papers claiming to settle a major open question. Based on the 2026 call. Does not judge whether the idea is good. |
| [sat-workflow](skills/sat-workflow/) | Use when planning a SAT submission cycle from abstract to camera-ready, using the revised 2026 dates (abstract 2 March, paper 10 March, rebuttal 13 to 18 April, notification 30 April, camera-ready 14 May) as a template. Builds a backward plan. Does not state next year's dates. |
| [sat-writing-style](skills/sat-writing-style/) | Use when drafting a SAT paper: self-containment within the page limit, contribution per page, theory versus engineering writing, the call's generative-AI rule and LIPIcs conventions. Based on the 2026 call. Does not rewrite prose for you. |
| [sat-related-work](skills/sat-related-work/) | Use when writing or auditing the related-work section of a SAT paper, with solver and encoding comparisons, a tool paper's enhancement over earlier versions and fair citation of competitions and solvers. Does not claim a complete survey. |
| [sat-experiments](skills/sat-experiments/) | Use when designing or auditing the experimental evaluation of a SAT paper: instance sets, solver versions, time and memory limits, PAR scores and cactus plots, answer validation and honest reporting of unsolved instances. Does not run experiments. |
| [sat-reproducibility](skills/sat-reproducibility/) | Use when making a SAT result reproducible: data and implementation shared with the submission, the supplement format, tool-paper artifact and manual, pinned solver versions and checkable answers. Does not guarantee acceptance of any badge, since the call describes none. |
| [sat-supplementary](skills/sat-supplementary/) | Use when deciding what goes in the SAT body, the appendices and the single-file supplement. The call says reviewers need not read appendices and consult the supplement at their discretion. Gives a placement table. Does not state an appendix page limit, which the call does not give. |
| [sat-artifact](skills/sat-artifact/) | Use when preparing the publicly available artifact that the SAT call expects with a tool paper: usage description or manual, versions, licence and an archive with a persistent identifier. The 2026 call describes no separate artifact-evaluation track or badges. Does not promise a badge. |
| [sat-submission](skills/sat-submission/) | Use when auditing the final SAT PDF and form: LIPIcs style, long 9 to 15, short or tool up to 8 pages excluding references and appendices, single-blind, one-file supplement and no AI-generated text. Reports blockers. Does not edit the paper. |
| [sat-review-process](skills/sat-review-process/) | Use when you need to know how a SAT paper is reviewed: single-blind review, the same quality standards for long and short papers, reviewers not required to read appendices, the rebuttal and the awards. States what the call does not say. Does not predict outcomes. |
| [sat-author-response](skills/sat-author-response/) | Use when writing the SAT rebuttal (13 to 18 April in the 2026 cycle): triage reviews, answer with evidence from the submission and supplement, and avoid promises that the call does not allow. Does not state a rebuttal length or format, which the call does not give. |
| [sat-camera-ready](skills/sat-camera-ready/) | Use when preparing the SAT camera-ready: LIPIcs proceedings under CC-BY with authors retaining rights, the 14 May 2026 deadline as a template, the AI rule and presenter registration. Does not state a camera-ready page limit, which the call does not give. |
| [sat-oral](skills/sat-oral/) | Use when preparing a SAT talk: the long or short classification sets the time, a single presenter attends, and the audience spans solver builders, theorists and application users. Does not state a talk length, which the call does not give. |
| [sat-poster](skills/sat-poster/) | Use when making a poster for SAT or a co-located FLoC session of a SAT result. One claim, one plot, a spoken tour. The 2026 call describes no poster track, so follow the instructions of the session you present in. Does not assume a board size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/sat/skills/* ~/.claude/skills/
cp -R packs/sat/skills/* ~/.agents/skills/
cp -R packs/sat/skills/* ~/.gemini/config/skills/
```
