# ICER skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ICER

ICER is the ACM Conference on International Computing Education Research, with a research paper track that is the only track described in depth. Papers are double-anonymous, 18 single-column pages excluding references in the ACM submission format, and published through ACM TAPS, so accepted authors submit source files. Appendices count toward the page limit, additional material must be anonymous and external, and reviewers need not read it. Review has at least three reviewers and a meta-reviewer, four published criteria, no acceptance quota and no author rebuttal; instead a conditional accept gives one week for minor revisions. The AI policy bans AI-generated multi-sentence text and allows spelling and grammar help without declaration. The 2026 conference (Uppsala, 11 to 14 August 2026) has been held, and the 2027 call was not posted where it could be read, so these are the 2026 rules.

Call: https://icer2026.acm.org/track/icer-2026-papers

Stored length: Research papers are 18 single-column pages excluding references, double-anonymous, ACM TAPS, HotCRP. Abstract 20 February 2026 and paper 27 February 2026 for the 2026 cycle. Read on 2026-12-09 from the 2026 call.

| Skill | What it does |
|---|---|
| [icer-topic-selection](skills/icer-topic-selection/) | Use when judging whether a paper belongs at ICER, the ACM computing education research conference, and whether the research track, lightning talks and posters, work in progress or the doctoral consortium fits; or whether SIGCSE TS, ITiCSE, Koli Calling or a journal is better. Does not draft the paper. |
| [icer-workflow](skills/icer-workflow/) | Use when scheduling an ICER submission: the early February title-and-abstract and paper dates, conditional-accept week, TAPS final version, HotCRP, ethics declarations and ORCIDs. Uses the 2026 dates as the template. Does not write sections. |
| [icer-writing-style](skills/icer-writing-style/) | Use when writing or tightening an ICER paper in 18 single-column pages excluding references: a structured abstract, self-contained methods, accessible text, positionality statements and the AI-writing policy. Does not check the template. |
| [icer-related-work](skills/icer-related-work/) | Use when writing the prior-work and theory section of an ICER paper, which the first review criterion judges: grounding, theory, replication, anonymity when citing yourself, and overlap with your own earlier work. Does not run the literature search. |
| [icer-experiments](skills/icer-experiments/) | Use when planning or auditing the methods and evidence in an ICER paper: soundness relative to claims, qualitative and quantitative standards, power, replication and the guidance reviewers receive on what not to criticise. Does not run anything or give ethics approval. |
| [icer-reproducibility](skills/icer-reproducibility/) | Use when making an ICER paper reproducible or recoverable: methods clear enough to repeat, self-contained text, anonymous external material for codebooks, and replication papers. Does not certify results or claim artifact badges. |
| [icer-supplementary](skills/icer-supplementary/) | Use when deciding what to do about supplementary material for an ICER research paper: appendices count toward the page limit, additional material must be anonymous and external, and reviewers are not asked to read it. Does not shorten the paper for you. |
| [icer-artifact](skills/icer-artifact/) | Use when releasing instruments, codebooks, course materials or software for an ICER paper, anonymously for review and openly after acceptance, with student privacy in mind. Does not claim an ICER artifact evaluation or badges exist. |
| [icer-submission](skills/icer-submission/) | Use when auditing the final ICER PDF and HotCRP entry: single-column anonymous ACM template, 18 pages excluding references, appendices before references, anonymisation, ethics checkboxes and the structured abstract. Reports blockers. Does not edit the paper. |
| [icer-review-process](skills/icer-review-process/) | Use when you want to know how ICER judges papers: double-anonymous review, at least three reviewers and a meta-reviewer, the four review criteria, conditional accept, desk rejection and no acceptance quota. Explains from the 2026 guidelines. Does not forecast a decision. |
| [icer-author-response](skills/icer-author-response/) | Use when you receive ICER decisions: the 2026 process has no rebuttal, but conditional acceptance gives one week for minor revisions. Covers how to read a meta-review, how to respond to conditions, and what to do after rejection. Does not invent a response window. |
| [icer-camera-ready](skills/icer-camera-ready/) | Use when preparing an accepted ICER paper for the ACM Digital Library through TAPS: submitting source files not a PDF, deanonymising, ORCIDs, open access charges and the final deadline. Does not state a final page limit, which the call does not give. |
| [icer-oral](skills/icer-oral/) | Use when preparing an ICER research talk: one finding for a computing education audience, method transparency, and likely questions about validity and context. Does not state a slot length or format, which the programme sets. |
| [icer-poster](skills/icer-poster/) | Use when designing a poster for ICER: for the Lightning Talks and Posters track, a work-in-progress poster or a companion to a research talk. One finding, one figure and a spoken tour. Does not assume a board size, which the call does not state. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/icer/skills/* ~/.claude/skills/
cp -R packs/icer/skills/* ~/.agents/skills/
cp -R packs/icer/skills/* ~/.gemini/config/skills/
```
