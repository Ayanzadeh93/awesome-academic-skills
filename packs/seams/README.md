# SEAMS skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about SEAMS

SEAMS is the ACM/IEEE Symposium on Software Engineering for Adaptive and Self-Managing Systems, co-located with ICSE (Dublin, 26 and 27 April 2027). The research track has full (10 pages plus 2 for references), short (6 plus 1) and industry (4 plus 1) papers in IEEE format with lightweight double-anonymous review by at least three PC members. A single round of submission allows a revision with a response letter, and criteria differ by paper type. Fabricated references lead to desk rejection, preprints need a different title, generative AI use must be disclosed apart from grammar editing, and artifacts go to a separate track with badges. The call text read does not state an oral or poster format.

Call: https://conf.researchr.org/track/seams-2027/seams-2027-research-track

Stored length: Full 10+2, short 6+1, industry 4+1, IEEEtran conference format, lightweight double-anonymous, HotCRP. Paper 23 October 2026, notification 3 December 2026, revisions 5 January 2027, revision decision 15 January 2027, camera-ready 29 January 2027. Read on 2026-12-10 from the 2027 call.

| Skill | What it does |
|---|---|
| [seams-topic-selection](skills/seams-topic-selection/) | Use when judging whether a paper belongs at SEAMS, the ACM/IEEE Symposium on Software Engineering for Adaptive and Self-Managing Systems, and whether the full, short or industry paper type fits; or whether ICSE, FSE, ICAC or a journal is better. Does not draft the paper. |
| [seams-workflow](skills/seams-workflow/) | Use when scheduling a SEAMS 2027 submission: the 23 October paper deadline, the 3 December notification of accept, revision or reject, the 5 January revision with a response letter and the 29 January camera-ready. Assigns owners and dates. Does not write sections. |
| [seams-writing-style](skills/seams-writing-style/) | Use when writing or tightening a SEAMS paper in the IEEE conference format: full, short or industry length, an explicit adaptation loop, lightweight double-anonymous prose, and the GenAI and reference rules. Does not check the template. |
| [seams-related-work](skills/seams-related-work/) | Use when positioning a SEAMS paper against self-adaptive systems literature under lightweight double-anonymous review: preprints with a different title, concurrent submission, shared submission lists and fabricated references. Does not run the search. |
| [seams-experiments](skills/seams-experiments/) | Use when planning or auditing the evidence in a SEAMS paper: scenarios and uncertainty, baselines, repeated runs of adaptive behaviour, guarantees versus measurements, case studies, and the criteria that differ by paper type. Does not run anything. |
| [seams-reproducibility](skills/seams-reproducibility/) | Use when making a SEAMS paper verifiable: the verifiability criterion for full papers, anonymised online material during review, the separate artifact track with badges, and what to record for adaptive and learning-based systems. Does not certify results or award badges. |
| [seams-supplementary](skills/seams-supplementary/) | Use when deciding what material goes beyond a SEAMS paper: the page limits by paper type, anonymised additional online material, and what the call does not state about a separate supplementary file. Does not shorten the paper for you. |
| [seams-artifact](skills/seams-artifact/) | Use when planning an artifact for SEAMS: the separate artifact track with badges, what the research call states and what it leaves to the artifact page, plus the archive and README basics for adaptive systems. Does not state badge names or dates, which this call text did not give. |
| [seams-submission](skills/seams-submission/) | Use when auditing the final SEAMS PDF and HotCRP entry: IEEEtran conference format, page limit for the paper type, lightweight double-anonymous text, a preprint with a different title, GenAI disclosure, ACM human-participants declaration and ORCIDs. Reports blockers. Does not edit the paper. |
| [seams-review-process](skills/seams-review-process/) | Use when you want to know how SEAMS 2027 judges papers: lightweight double-anonymous review by at least three PC members, accept, revision or reject, criteria by paper type, and desk rejection for fabricated references. Explains from the call. Does not forecast a decision. |
| [seams-author-response](skills/seams-author-response/) | Use when you receive a revision decision at SEAMS 2027 and must write the revised paper and the response letter by 5 January 2027. Covers triage and structure. Does not invent a length limit for the letter or allow a new contribution. |
| [seams-camera-ready](skills/seams-camera-ready/) | Use when preparing an accepted SEAMS paper: the 29 January 2027 camera-ready date, IEEE and ACM digital library publication, restoring names, ORCIDs and the human-participants declaration. Does not state a final page limit or copyright form, which the call text read here does not give. |
| [seams-oral](skills/seams-oral/) | Use when preparing a SEAMS talk: one adaptation claim, a drawn loop, an evidence slide with baselines and a demonstration, and likely questions about uncertainty and generality. Does not state a slot length or format, which the programme sets. |
| [seams-poster](skills/seams-poster/) | Use when designing a poster for SEAMS: one adaptation claim, a drawn loop, a trace figure and a spoken tour. Does not assume that the symposium has a poster session or a board size, which the call text read here does not state. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/seams/skills/* ~/.claude/skills/
cp -R packs/seams/skills/* ~/.agents/skills/
cp -R packs/seams/skills/* ~/.gemini/config/skills/
```
