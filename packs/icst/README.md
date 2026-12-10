# ICST skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ICST

ICST is the IEEE International Conference on Software Testing, Verification and Validation. The 2027 research track takes full papers only, at most 10 pages including all text, figures, tables and appendices plus 2 pages of references, in two-column IEEE format with double-blind review by at least three programme committee members. New this year, the initial notification is accept, major revision or reject; a major revision gets about five weeks and an Author Response document, and the same reviewers re-review. An anonymised replication package is expected, generative AI use must be disclosed in an anonymised acknowledgments statement, and references are screened. Artifact Evaluation is single-anonymous, for accepted papers only, with IEEE Artifact Available and Artifact Reviewed badges. The call does not state review criteria, an oral or poster format or a camera-ready page limit.

Call: https://conf.researchr.org/track/icst-2027/icst-2027-research-papers

Stored length: Full papers only: 10 pages including appendices plus 2 for references, IEEE two-column, double-blind, HotCRP. Paper 2 November 2026, initial notification 22 December 2026 (accept, major revision or reject), revision 31 January 2027, final notification 20 February 2027, camera-ready 18 March 2027. Read on 2026-12-10 from the 2027 call.

| Skill | What it does |
|---|---|
| [icst-topic-selection](skills/icst-topic-selection/) | Use when judging whether a paper belongs at ICST, the IEEE software testing, verification and validation conference, and whether the research track, industry, new ideas, registered reports or journal-first fits; or whether ICSE, FSE, ISSTA or a journal is better. Does not draft the paper. |
| [icst-workflow](skills/icst-workflow/) | Use when scheduling an ICST 2027 submission: the 2 November paper deadline, the new initial notification of accept, major revision or reject, a five-week revision window, camera-ready and in-person presentation. Assigns owners and dates. Does not write sections. |
| [icst-writing-style](skills/icst-writing-style/) | Use when writing or tightening an ICST paper in 10 pages of IEEE two-column format with 2 extra pages of references: a clear fault or property, concrete subjects, third-person self-citation, and the generative AI disclosure. Does not check the template. |
| [icst-related-work](skills/icst-related-work/) | Use when positioning an ICST paper against testing, analysis and verification literature under double-blind review: preprints, concurrent submission, self-citation and the reference screening the 2027 call announces. Does not run the search. |
| [icst-experiments](skills/icst-experiments/) | Use when planning or auditing the evaluation of an ICST paper: subjects, baselines, budgets, repeated runs for randomised techniques, statistical tests, fault and bug evidence, and threats to validity. Does not run anything. |
| [icst-reproducibility](skills/icst-reproducibility/) | Use when making an ICST paper reproducible: the anonymised replication package the 2027 call expects at submission, explaining its absence, archival after acceptance, and recording generative AI use. Does not certify results or award badges. |
| [icst-supplementary](skills/icst-supplementary/) | Use when deciding what material to supply beyond an ICST paper: appendices that count toward the 10 pages, an anonymised replication package, and what the call does not state about a separate supplementary file. Does not shorten the paper for you. |
| [icst-artifact](skills/icst-artifact/) | Use when preparing an artifact for the ICST 2027 Artifact Evaluation track, open only to authors of accepted research papers: IEEE Artifact Available and Artifact Reviewed badges, Docker or VM images, the archival repository, the README sections and the two-page abstract. Does not promise a badge. |
| [icst-submission](skills/icst-submission/) | Use when auditing the final ICST PDF and HotCRP entry: IEEE two-column letter template, 10 pages including appendices plus 2 for references, double-blind text and artifacts, AI disclosure and the replication package. Reports blockers. Does not edit the paper. |
| [icst-review-process](skills/icst-review-process/) | Use when you want to know how ICST 2027 judges papers: double-blind review by at least three programme committee members, the new accept, major revision or reject decision, reference screening, generative AI rules for reviewers and desk rejection. Explains from the call. Does not forecast a decision. |
| [icst-author-response](skills/icst-author-response/) | Use when you receive a major revision decision at ICST 2027 and must write the revised paper, the marked-changes version and the Author Response document within about five weeks. Covers triage and structure. Does not invent a length limit or accept new contributions. |
| [icst-camera-ready](skills/icst-camera-ready/) | Use when preparing an accepted ICST paper: the 18 March 2027 camera-ready date, restoring names, the AI disclosure, registration and in-person presentation. Does not state a final page limit or publisher form, which the call does not give. |
| [icst-oral](skills/icst-oral/) | Use when preparing an ICST research talk: one claim for a testing audience, the evidence slide with equal-budget baselines, a live example, and likely questions about subjects, flakiness and threats. Does not state a slot length, which the programme sets. |
| [icst-poster](skills/icst-poster/) | Use when designing a poster for ICST: for the Posters track, a companion to a research talk or a New Ideas and Emerging Results paper. One claim, one figure and a spoken tour. Does not assume a board size, which the call does not state. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/icst/skills/* ~/.claude/skills/
cp -R packs/icst/skills/* ~/.agents/skills/
cp -R packs/icst/skills/* ~/.gemini/config/skills/
```
