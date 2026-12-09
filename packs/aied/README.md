# AIED skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about AIED

AIED is the International Conference on Artificial Intelligence in Education, run by the International AIED Society and published in Springer LNAI. Each submission names a primary area of interest (technical, human or societal) and the call says what the primary contribution must be in each. Full papers are 14 pages and short papers 8, both including references, and appendices are not accepted: submissions must be self-contained, with an optional anonymised repository or pre-registration link that reviewers need not read. Review is double-masked, and a full paper can be accepted as a short paper and a short paper as a poster. The Main Track call describes no author rebuttal, number of reviews or preprint rule. The 2027 theme is fostering human agency through pedagogically grounded AI, and presenters must be on site in Adelaide. Sub-track and Doctoral Consortium calls had not been posted on the read date.

Call: https://aied-conference.com/2027/call-for-papers/main-track

Stored length: Full papers are 14 pages and short papers 8 pages including references, Springer LNAI, no appendices, double-masked. Abstract 22 January 2027, paper 1 February 2027. Read on 2026-12-09 from the 2027 call.

| Skill | What it does |
|---|---|
| [aied-topic-selection](skills/aied-topic-selection/) | Use when judging whether a paper belongs at AIED and in which area of interest (technical, human or societal), and whether full paper, short paper, a sub-track, or a venue such as LAK, EDM, ITS, L@S or CHI fits better. Does not draft the paper. |
| [aied-workflow](skills/aied-workflow/) | Use when scheduling an AIED 2027 submission: abstract on 22 January, paper on 1 February, notification, camera-ready, on-site registration, and planning studies so evidence exists before the deadline. Does not write sections. |
| [aied-writing-style](skills/aied-writing-style/) | Use when writing or tightening an AIED paper in Springer LNAI format: 14 pages for full papers or 8 for short papers, references included, an area of interest chosen, and a double-masked draft with ethics woven in. Does not check the template. |
| [aied-related-work](skills/aied-related-work/) | Use when positioning an AIED paper across AI, learning sciences and policy literatures under double-masked review: citing your own work in the third person, masking system names, and what the call does not say about preprints or dual submission. Does not run the search. |
| [aied-experiments](skills/aied-experiments/) | Use when planning or auditing the evidence in an AIED paper: learning outcomes, study design, samples, offline evaluation of models, simulated students, and how reviewers read pedagogical grounding. Does not run anything or advise on ethics approval. |
| [aied-reproducibility](skills/aied-reproducibility/) | Use when making an AIED paper reproducible: an anonymised repository or pre-registration link, study instruments, data governance and privacy for learner data, and what reviewers are and are not required to look at. Does not certify results. |
| [aied-supplementary](skills/aied-supplementary/) | Use when deciding what to do about supplementary material for an AIED submission: appendices are not accepted, an anonymised repository or pre-registration link is allowed, and reviewers need not read either. Does not shorten the paper for you. |
| [aied-artifact](skills/aied-artifact/) | Use when releasing code, tutoring systems, instruments or data for an AIED paper, anonymously for review and openly after acceptance, with learner privacy in mind. Does not claim an AIED artifact evaluation or badges exist. |
| [aied-submission](skills/aied-submission/) | Use when auditing the final AIED PDF and submission entry: Springer format, 14 or 8 pages including references, no appendix, double-masked text, area of interest chosen. Reports blockers. Does not edit the paper. |
| [aied-review-process](skills/aied-review-process/) | Use when you want to know how AIED 2027 judges papers: double-masked review, how full papers can be accepted as short papers and short papers as posters, area of interest, ethics and what the call does not describe. Explains from the call. Does not forecast a decision. |
| [aied-author-response](skills/aied-author-response/) | Use when you receive AIED reviews and want to know what to do: the 2027 call describes no author response, so this covers what is stated, how to triage reviews for the camera-ready, and what to do if a paper is moved to short or poster. Does not invent a rebuttal window. |
| [aied-camera-ready](skills/aied-camera-ready/) | Use when preparing an accepted AIED paper for Springer LNAI: ORCIDs, restoring names, camera-ready by 21 April 2027, one on-site registration per paper and a presenter in Adelaide. Does not state a camera-ready page limit or licence, which the call does not give. |
| [aied-oral](skills/aied-oral/) | Use when preparing an AIED long or short oral talk: one learning claim, the evidence slide, a pedagogical frame for a mixed AI and education audience, and likely questions. Does not state slot lengths, which the programme sets. |
| [aied-poster](skills/aied-poster/) | Use when designing the poster for an AIED short paper accepted as a poster, or a companion poster for a talk: one learning claim, one figure, and a spoken tour for researchers and teachers. Does not assume a board size, which the call does not state. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/aied/skills/* ~/.claude/skills/
cp -R packs/aied/skills/* ~/.agents/skills/
cp -R packs/aied/skills/* ~/.gemini/config/skills/
```
