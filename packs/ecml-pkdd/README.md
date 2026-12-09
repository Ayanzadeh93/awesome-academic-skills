# ECML PKDD skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ECML PKDD

ECML PKDD joins machine learning and data mining in one Springer LNCS conference. Research and Applied Data Science papers are at most 16 pages with references included, an appendix goes in a separate file, and review is double-blind with a best-effort anonymisation rule. Authors declare generative AI use inside the paper, the author list is final at submission, and every accepted paper must be presented in person by an author. A journal track with the Machine Learning journal and the Data Mining and Knowledge Discovery journal runs on its own cutoffs and is single-blind. The 2027 conference (Eindhoven, 30 August to 3 September 2027) was announced but its call was not posted on the read date, so these are the 2026 rules.

Call: https://ecmlpkdd.org/2026/submissions-research-track/

Stored length: Research and Applied Data Science submissions are at most 16 pages in Springer LNCS, references included, with up to 10 MB of additional material. Read on 2026-12-09 from the 2026 call.

| Skill | What it does |
|---|---|
| [ecml-pkdd-topic-selection](skills/ecml-pkdd-topic-selection/) | Use when judging whether a paper belongs in the ECML PKDD Research track, Applied Data Science track, journal track or PhD Forum, or whether NeurIPS, ICML, KDD, ECAI or a journal is the better home. Tests fit against the call. Does not draft the paper. |
| [ecml-pkdd-workflow](skills/ecml-pkdd-workflow/) | Use when scheduling an ECML PKDD project from idea to camera-ready, or turning last cycle's dates into a plan for the next one. Assigns owners and back-dates from the abstract and paper deadlines. Does not write sections. |
| [ecml-pkdd-writing-style](skills/ecml-pkdd-writing-style/) | Use when writing or tightening ECML PKDD prose inside 16 pages that include references: contribution framing for ML and data mining readers, anonymous self-reference, the Generative AI declaration, and trimming. Does not check the template. |
| [ecml-pkdd-related-work](skills/ecml-pkdd-related-work/) | Use when positioning an ECML PKDD paper against machine learning and data mining literature under double-blind review, with references counted inside the 16 pages. Covers self-citation, preprints and concurrent work. Does not search papers for you. |
| [ecml-pkdd-experiments](skills/ecml-pkdd-experiments/) | Use when planning experiments for an ECML PKDD paper: baselines, data splits, hyperparameter budgets, repeated runs, statistical tests, and the real-world evidence an Applied Data Science paper needs. Does not run anything. |
| [ecml-pkdd-reproducibility](skills/ecml-pkdd-reproducibility/) | Use when making an ECML PKDD paper reproducible: repositories for code and data, anonymous links during review, versions that match the paper, proprietary data alternatives, and the AI-use record. Does not certify results. |
| [ecml-pkdd-supplementary](skills/ecml-pkdd-supplementary/) | Use when deciding what goes in an ECML PKDD appendix and additional materials: the separate appendix upload, the 10 MB allowance, what must stay inside the 16 pages, and anonymity of files. Does not shorten the main paper for you. |
| [ecml-pkdd-artifact](skills/ecml-pkdd-artifact/) | Use when releasing code, models or datasets linked to an ECML PKDD paper, both anonymously during review and publicly with the proceedings. Does not claim an artifact evaluation or badges exist. |
| [ecml-pkdd-submission](skills/ecml-pkdd-submission/) | Use when auditing the final ECML PKDD PDF and CMT entry: 16 pages with references in LNCS, no margin tricks, blank author block, best-effort anonymity, separate appendix, conflicts and reviewer details. Reports blockers. Does not edit the paper. |
| [ecml-pkdd-review-process](skills/ecml-pkdd-review-process/) | Use when you want to know how ECML PKDD judges papers: double-blind rules, who sees what, reviewer count, criteria by track, reviewer duties, and what the call does not say about rebuttal. Explains from the call. Does not predict a decision. |
| [ecml-pkdd-author-response](skills/ecml-pkdd-author-response/) | Use when reviews arrive on an ECML PKDD submission and you need to know what response, if any, the call allows, or to plan the camera-ready changes and, for the journal track, the revision. Does not invent a rebuttal channel. |
| [ecml-pkdd-camera-ready](skills/ecml-pkdd-camera-ready/) | Use when preparing an accepted ECML PKDD paper for Springer LNCS: restoring authors, fixed author list, AI declaration, registration and in-person presentation. Does not submit files or set the final page limit. |
| [ecml-pkdd-oral](skills/ecml-pkdd-oral/) | Use when preparing a talk for an accepted ECML PKDD paper: one claim for a mixed machine learning and data mining audience, the evidence slide, and likely questions. Does not state a slot length, which the programme sets. |
| [ecml-pkdd-poster](skills/ecml-pkdd-poster/) | Use when designing a poster for an ECML PKDD paper or the PhD Forum: A1 portrait stand, one claim, one figure, a spoken tour. Does not assume a session time or a printing service. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/ecml-pkdd/skills/* ~/.claude/skills/
cp -R packs/ecml-pkdd/skills/* ~/.agents/skills/
cp -R packs/ecml-pkdd/skills/* ~/.gemini/config/skills/
```
