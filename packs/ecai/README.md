# ECAI skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ECAI

ECAI is the European Conference on Artificial Intelligence, run by EurAI, and its Main Track is broad: fifteen AI areas plus a Responsible AI track inside the same submission. Papers are double-blind, 7 pages of main text plus up to 2 pages for references and an ethics statement, in the ECAI LaTeX template. Review has two phases: Phase 1 can reject a paper early with no author response, and papers that continue get a concise response and a third review. Each paper needs a nominated reciprocal reviewer from among its authors, there is a submission quota per person, and an author must present in person. Generative AI cannot be an author and its use in the method must be documented. PAIS, the applications track, uses the same dates but is single-blind. The call for the 2027 edition (Athens, 2 to 7 October 2027) was current on the read date.

Call: https://ecai2027.org/calls/main-track.html

Stored length: Main Track papers are double-blind, 7 pages of main text plus up to 2 pages for references and an ethics statement, with up to 50 MB of anonymised supplementary material. Abstract 26 April 2027, full paper 30 April 2027. Read on 2026-12-09 from the 2027 call.

| Skill | What it does |
|---|---|
| [ecai-topic-selection](skills/ecai-topic-selection/) | Use when judging whether a paper belongs in the ECAI Main Track, the Responsible AI track or PAIS, or whether IJCAI, AAAI, NeurIPS, a specialist venue or a journal is a better home. Tests fit against the 2027 call. Does not draft the paper. |
| [ecai-workflow](skills/ecai-workflow/) | Use when scheduling an ECAI 2027 submission: abstract and full-paper deadlines, author freeze, reciprocal reviewer, two-phase review, the author response window and camera-ready. Assigns owners and dates. Does not write sections. |
| [ecai-writing-style](skills/ecai-writing-style/) | Use when writing or tightening an ECAI paper in 7 pages of main text plus 2 for references: a 100 to 300 word abstract that drives reviewer assignment, claims for a broad AI audience, and anonymous prose. Does not check the template. |
| [ecai-related-work](skills/ecai-related-work/) | Use when positioning an ECAI paper across AI subfields under double-blind review, handling third-person self-citation, preprints, concurrent submission and resubmission from another conference. Does not run the search. |
| [ecai-experiments](skills/ecai-experiments/) | Use when planning experiments or analysis for an ECAI paper whose evidence must fit 7 pages: choosing baselines, budgets, repeated runs, tests, and showing failure cases for a broad AI audience. Does not run anything. |
| [ecai-reproducibility](skills/ecai-reproducibility/) | Use when making an ECAI paper reproducible: anonymous code and data for review, persistent archives after acceptance, no mutable web links, documented generative AI use, and what readers must receive. Does not certify results. |
| [ecai-supplementary](skills/ecai-supplementary/) | Use when deciding what goes into ECAI supplementary material: 50 MB anonymised appendix, proofs, data or code, what must stay in the 7 pages, and how to avoid using supplements to dodge the limit. Does not shorten the paper for you. |
| [ecai-artifact](skills/ecai-artifact/) | Use when releasing code, models or data for an ECAI paper, anonymously for review and publicly after acceptance. Does not claim an ECAI artifact evaluation or badges exist. |
| [ecai-submission](skills/ecai-submission/) | Use when auditing the final ECAI PDF and submission entry: 7 pages of body plus 2 for references and ethics, double-blind template, abstract and keywords, ORCIDs, quota, reciprocal reviewer and resubmission bundle. Reports blockers. Does not edit the paper. |
| [ecai-review-process](skills/ecai-review-process/) | Use when you want to know how ECAI 2027 judges papers: double-blind review, two phases with early rejection, the author response, reciprocal reviewing, ethics flags and PAIS differences. Explains from the call. Does not forecast a decision. |
| [ecai-author-response](skills/ecai-author-response/) | Use when drafting an ECAI author response in the 2027 response period after Phase 1: triage, correcting misreadings, answering reviewer questions, and keeping within what the call allows. Does not invent a length limit or new results. |
| [ecai-camera-ready](skills/ecai-camera-ready/) | Use when preparing an accepted ECAI paper for the proceedings: restoring names, ethics concerns, supporting material archive, registration and in-person presentation. Does not state the final page limit or licence, which the organisers announce. |
| [ecai-oral](skills/ecai-oral/) | Use when preparing an ECAI presentation, oral or poster spotlight: one claim for a broad AI audience, the single evidence slide and likely questions. Does not state a slot length, which the programme sets. |
| [ecai-poster](skills/ecai-poster/) | Use when designing the poster for an ECAI paper, including the combined poster and spotlight format: one claim, one figure, a spoken tour. Does not assume a board size or printing service. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/ecai/skills/* ~/.claude/skills/
cp -R packs/ecai/skills/* ~/.agents/skills/
cp -R packs/ecai/skills/* ~/.gemini/config/skills/
```
