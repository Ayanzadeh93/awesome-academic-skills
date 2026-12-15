# CP skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about CP

CP is the International Conference on Principles and Practice of Constraint Programming, held in 2026 in Lisbon as part of FLoC 2026. It has two mutually exclusive tracks, technical (contributions made to CP) and application (contributions made with CP), with optional primary keywords in place of the former specialised tracks. Full papers are up to 15 pages and short papers up to 8, excluding references and appendices, in LIPIcs format; clearly marked appendices of up to 6 or 3 pages do not count. Review is double-blind in HotCRP, over-length or identifying papers are rejected without review, and there is a single rebuttal. It adopts the AAAI generative-AI policy. Only the 2026 call was read, which describes no artifact evaluation, camera-ready page limit, award or talk length.

Call: https://satlive.org/2026/01/20/cp26-cfp.html

Stored length: Full papers up to 15 pages, short up to 8, references and appendices excluded; clearly marked appendices up to 6 (full) or 3 (short) not counted; LIPIcs; double-blind; HotCRP; abstract of at most 150 words. 2026 dates: abstract 28 February, paper 7 March, rebuttal 9-12 April, notification 30 April, camera-ready 7 May (AoE). Read on 2026-12-14 from the 2026 call.

| Skill | What it does |
|---|---|
| [cp-topic-selection](skills/cp-topic-selection/) | Use when deciding whether a result fits the Principles and Practice of Constraint Programming conference and which track, technical or application, and which optional primary keywords to pick, plus full versus short paper. Based on the 2026 call. Does not judge whether the idea is good. |
| [cp-workflow](skills/cp-workflow/) | Use when planning a CP submission cycle from abstract registration to camera-ready, using the 2026 dates (abstract 28 February, paper 7 March, single rebuttal 9 to 12 April, notification 30 April, camera-ready 7 May) as a template. Builds a backward plan. Does not state next year's dates. |
| [cp-writing-style](skills/cp-writing-style/) | Use when drafting a CP paper: technical versus application framing, self-containment without appendices, double-blind wording, the inclusive-description and greyscale guidance and the call's generative-AI rule. Based on the 2026 call. Does not rewrite prose for you. |
| [cp-related-work](skills/cp-related-work/) | Use when writing or auditing the related-work section of a CP paper, mapping propagation, search, modelling, OR, SAT and ML neighbours, citing your own work without revealing identity, and comparing with solvers fairly. Does not claim a complete survey. |
| [cp-experiments](skills/cp-experiments/) | Use when designing or auditing the evaluation of a CP paper: benchmark selection, solver and model versions, limits, optimal and best-found solutions, anonymised code and data links, and honest reporting of failures. Does not run experiments. |
| [cp-reproducibility](skills/cp-reproducibility/) | Use when making a CP result reproducible under double-blind review: anonymised code and data links, pinned solver and model versions, seeds, raw logs and a build recipe, with a persistent archive after acceptance. The 2026 call describes no artifact evaluation. Does not promise a badge. |
| [cp-supplementary](skills/cp-supplementary/) | Use when deciding what goes in the CP body, the clearly marked appendix of up to 6 pages (full) or 3 pages (short) that does not count toward the limit, and anonymised supplemental material. Gives a placement table. Does not allow an unmarked appendix to be uncounted. |
| [cp-artifact](skills/cp-artifact/) | Use when packaging code, models and data for a CP paper. The 2026 call describes no artifact-evaluation track, so this covers an anonymised mirror at submission, a persistent archive after acceptance and a reader-ready README. Does not claim a badge. |
| [cp-submission](skills/cp-submission/) | Use when auditing the final CP PDF and HotCRP entry: LIPIcs, 15 or 8 pages excluding references and appendices, marked appendices of at most 6 or 3 pages, no identifying text or links, the 150-word abstract and one-track rule. Reports blockers. Does not edit the paper. |
| [cp-review-process](skills/cp-review-process/) | Use when you need to know how a CP paper is reviewed: double-blind review, one track, optional primary keywords for reviewer matching, a single rebuttal and what the call does not say about reviewers. Does not predict outcomes. |
| [cp-author-response](skills/cp-author-response/) | Use when writing the single CP rebuttal (9 to 12 April in the 2026 cycle): triage reviews, answer with evidence from the submission, keep anonymity and avoid unallowed promises. Does not state a rebuttal length or whether new results are permitted, since the call does not give them. |
| [cp-camera-ready](skills/cp-camera-ready/) | Use when preparing the CP camera-ready: LIPIcs proceedings, the 7 May 2026 deadline as a template, restoring identity, adding the archived artifact link and checking the AI rule. Does not state a camera-ready page limit, which the call does not give. |
| [cp-oral](skills/cp-oral/) | Use when preparing a CP talk: both full and short papers get presentation time, the audience mixes solver builders, modellers, OR and ML researchers, and application talks need a lesson. Does not state a talk length, which the call does not give. |
| [cp-poster](skills/cp-poster/) | Use when making a poster for CP or a FLoC session of a CP result. One claim, one plot, a spoken tour and grey-scale-safe figures. The 2026 call describes no poster track, so follow the session's instructions. Does not assume a board size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/cp/skills/* ~/.claude/skills/
cp -R packs/cp/skills/* ~/.agents/skills/
cp -R packs/cp/skills/* ~/.gemini/config/skills/
```
