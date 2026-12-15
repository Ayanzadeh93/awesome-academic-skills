# TACAS skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about TACAS

TACAS is the Tools and Algorithms for the Construction and Analysis of Systems conference, held as part of ETAPS 2027 in Copenhagen (main conferences 12 to 15 April 2027). It accepts four submission types: research papers, case-study papers, regular tool papers and tool demonstration papers. The first three are at most 18 pages plus an optional appendix, demonstration papers at most 6, all excluding the bibliography, in Springer LNCS format, with at most 5 papers per author. Review is double-blind only for regular research papers, there is an author rebuttal, and a data availability statement is mandatory for every paper. Artifact evaluation is mandatory for tool and demonstration papers, submitted through OpenReview two weeks after the paper, and optional after acceptance for research and case-study papers. The call states no generative-AI policy and no talk length.

Call: https://etaps.org/2027/conferences/tacas/

Stored length: Research, case-study and regular tool papers: 18 pages plus optional appendix; tool demonstration: 6 pages plus optional appendix; page limits exclude the bibliography. LNCS, EasyChair, at most 5 papers per author. Paper 15 October 2026, mandatory tool artifact 29 October 2026, rebuttal 7-9 December 2026, notification 22 December 2026, voluntary artifacts 11 January 2027, final version 25 January 2027 (all AoE, firm). Read on 2026-12-14 from the 2027 call.

| Skill | What it does |
|---|---|
| [tacas-topic-selection](skills/tacas-topic-selection/) | Use when deciding whether a result belongs at TACAS 2027 and in which of its four submission categories: research, case study, regular tool or tool demonstration. Maps the claim to the category's stated obligations and its artifact rule. Does not judge whether the idea is good. |
| [tacas-workflow](skills/tacas-workflow/) | Use when planning the TACAS 2027 cycle from the 15 October 2026 paper deadline through rebuttal, notification and the January final version, including the mandatory tool artifact two weeks after submission. Builds a dated plan from the firm deadlines. Does not extend any deadline. |
| [tacas-writing-style](skills/tacas-writing-style/) | Use when drafting or revising the body of a TACAS paper in any of its four categories: precise claims about soundness and scope, the data availability statement, third-person self-citation for research papers and tool-paper structure. Does not rewrite prose for you. |
| [tacas-related-work](skills/tacas-related-work/) | Use when writing or auditing the related-work and comparison material of a TACAS paper, especially the tool-paper requirement to compare with other tools and with previous versions of the same tool. Builds a comparison table with versions and configurations. Does not claim completeness of any survey. |
| [tacas-experiments](skills/tacas-experiments/) | Use when designing or auditing the evaluation of a TACAS paper: benchmarks, baselines, resource limits, repeated runs, unknown and timeout results, and the tool-paper requirement to benchmark against other tools and earlier versions. Does not run experiments. |
| [tacas-reproducibility](skills/tacas-reproducibility/) | Use when making a TACAS result reproducible: the mandatory data availability statement, a pinned environment, version-pinned dependencies, a representative subset that runs in about 8 hours on a notebook, and the evidence an artifact evaluator will look for. Does not guarantee a badge. |
| [tacas-supplementary](skills/tacas-supplementary/) | Use when deciding what goes in the TACAS optional appendix, the paper body, the data availability statement and the artifact, given that page limits exclude the bibliography and the call allows an optional appendix. Does not state an appendix length, which the call does not give. |
| [tacas-artifact](skills/tacas-artifact/) | Use when preparing a TACAS 2027 artifact for OpenReview: the mandatory 29 October submission for tool and demo papers, the January voluntary route, the README and LICENSE contents, VM or Docker packaging, the smoke test and the open rebuttal. Does not promise a badge. |
| [tacas-submission](skills/tacas-submission/) | Use when auditing the final PDF and EasyChair entry for a TACAS 2027 paper: LNCS format, 18 or 6 pages excluding the bibliography, the data availability statement, double-blind rules for research papers, conflicts of interest and the five-paper cap. Reports blockers. Does not edit the paper. |
| [tacas-review-process](skills/tacas-review-process/) | Use when you need to understand how a TACAS 2027 paper is reviewed: double-blind scope, conflicts, the author rebuttal, the weight of artifact evaluation for tool papers and desk-rejection triggers. States what the call does not say about reviewers. Does not predict outcomes. |
| [tacas-author-response](skills/tacas-author-response/) | Use when writing the TACAS author rebuttal of 7 to 9 December 2026 or the separate artifact smoke-test answer and open rebuttal for tool papers. Triage reviews, answer with evidence from the submission, avoid promises. Does not state the rebuttal length, which the call does not give. |
| [tacas-camera-ready](skills/tacas-camera-ready/) | Use when preparing the TACAS 2027 final version due 25 January 2027: LNCS ARCoSS proceedings, gold open access under CC-BY, the data availability statement with DOIs, artifact badges on the title page and registration of an attending author. Does not state a final page limit, which the call does not give. |
| [tacas-oral](skills/tacas-oral/) | Use when preparing the TACAS 2027 presentation of an accepted paper: the on-site requirement, audience mix of verification, tools and case studies, a demo plan for tool papers and a Q&A rehearsal. Does not state a talk length, which the call does not give. |
| [tacas-poster](skills/tacas-poster/) | Use when designing a poster for ETAPS 2027, where the call says poster and tool demo sessions are organised over the week, for a TACAS result. One claim, one pipeline diagram, a spoken tour and a QR code to the artifact. Does not assume a board size, which the call does not state. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/tacas/skills/* ~/.claude/skills/
cp -R packs/tacas/skills/* ~/.agents/skills/
cp -R packs/tacas/skills/* ~/.gemini/config/skills/
```
