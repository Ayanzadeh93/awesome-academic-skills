# ICWS skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ICWS

ICWS is the IEEE International Conference on Web Services, part of the IEEE World Congress on SERVICES; the 2026 edition is in Sydney on 13 to 18 July 2026. The call is 2026-cycle and closed. Papers pick one of 11 themes, from service discovery and composition to AI in web services, benchmarks, Web 3.0 and large and small model collaboration. Regular papers have 7 to 10 pages of main content, short papers 4 to 6 and work-in-progress papers up to 3, with references extra, in IEEE two-column US Letter style and with five to eight keywords. Review is double-blind with at least three PC members, and rule violations are desk-rejected. A regular paper may be conditionally accepted as short. Optional artifact materials go in an EasyChair field as an anonymized PDF description with no page limit. Accepted papers need a paper designator and separate registration, and the presentation policy removes no-shows from IEEE Xplore, requires English and a video for remote presenters, and allows 20, 15 and 10 minutes including Q&A. AI-generated content is disclosed in the acknowledgments. The pages state no rebuttal, no badges and no poster session, and they give two camera-ready dates.

Call: https://services.conferences.computer.org/2026/icws/icws-call-for-papers/

Stored length: Regular 7 to 10 pages of main content, short 4 to 6, WIP up to 3, references extra, IEEE two-column US Letter, 5 to 8 keywords, double-blind. 2026 dates (AoE not stated): paper 8 March, extended and firm 22 March, notification 10 May, camera-ready and registration 31 May or 7 June, conference 13 to 18 July 2026. Read on 2026-12-15 from the 2026 call and authors pages.

| Skill | What it does |
|---|---|
| [icws-topic-selection](skills/icws-topic-selection/) | Use when deciding whether work fits ICWS, the IEEE International Conference on Web Services, which of its 11 research themes to choose and whether it is a regular, short or work-in-progress paper. Based on the 2026 call. Does not judge correctness. |
| [icws-workflow](skills/icws-workflow/) | Use when planning an ICWS submission against the 2026 schedule: one paper deadline with an extension, notification, camera-ready and registration, plus the separate registration rules and paper designators. Plans backwards from the dates. Does not write the paper. |
| [icws-writing-style](skills/icws-writing-style/) | Use when writing an ICWS paper: IEEE two-column style on US Letter, page ranges by paper type, five to eight keywords, a clear service contribution, and the AI-content disclosure in the acknowledgments. Does not rewrite the paper. |
| [icws-related-work](skills/icws-related-work/) | Use when writing related work for an ICWS submission under double-blind rules: names, affiliations and links removed, prior work in the third person or with blinded references, preprints allowed, and no simultaneous submission. Does not search the literature. |
| [icws-experiments](skills/icws-experiments/) | Use when designing or reporting ICWS evaluations: QoS measurement, service datasets and benchmarks, LLM and agent service benchmarks, case studies and the dataset-and-benchmark theme. The call sets no experimental standard. Does not run experiments. |
| [icws-reproducibility](skills/icws-reproducibility/) | Use when making an ICWS paper reproducible: the optional artifact materials uploaded with the submission, the PDF that describes them, anonymization of repositories, and what the artifact document must contain. Does not run the artifact. |
| [icws-supplementary](skills/icws-supplementary/) | Use when deciding what extra material accompanies an ICWS paper: the page ranges include appendices, the only extra upload is the optional anonymized artifact document, and reviewers' reading of it is not stated. Does not trim the paper. |
| [icws-artifact](skills/icws-artifact/) | Use when preparing the optional ICWS research artifacts: the compressed file uploaded in the EasyChair artifact field, the PDF description with links, user guide and environment, anonymization, and the absence of badges or a separate evaluation round in the call. Does not run the artifact. |
| [icws-submission](skills/icws-submission/) | Use when auditing the final ICWS PDF: IEEE two-column US Letter, page range by paper type with references extra, five to eight keywords, anonymity with no identity in text, figures, photos or links, a single PDF and the EasyChair submission. Reports blockers. Does not edit the paper. |
| [icws-review-process](skills/icws-review-process/) | Use when anticipating ICWS reviews: double-blind review by at least three program committee members, desk rejection for rule violations, conditional acceptance of a regular paper as a short paper, awards and a journal extension route. The pages give no review form or rebuttal. Does not predict scores. |
| [icws-author-response](skills/icws-author-response/) | Use when asked about an author response at ICWS: the 2026 pages describe none, only notification on 10 May and a camera-ready date, plus possible conditional acceptance as a short paper. This skill says what is and is not stated and how to prepare the revision. Does not invent a rebuttal. |
| [icws-camera-ready](skills/icws-camera-ready/) | Use when preparing an accepted ICWS paper: the IEEE camera-ready template, the camera-ready and registration date, a paper designator on every registration, the copyright release with optional Open Access, an AI-content disclosure and IEEE compliance checks. Does not state procedures the pages omit. |
| [icws-oral](skills/icws-oral/) | Use when preparing an ICWS talk: the presentation time including Q&A by paper type, the English-language rule, the hybrid mode, the no-show policy that removes papers from Xplore, mandatory pre-recorded videos for remote presenters and the replacement presenter. Does not set the slot. |
| [icws-poster](skills/icws-poster/) | Use when asked about posters at ICWS: the 2026 pages describe regular, short, work-in-progress, invited and workshop papers but no poster session or poster track. This skill says what is not stated, and points to the 3-page WIP type. Does not invent a poster track. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/icws/skills/* ~/.claude/skills/
cp -R packs/icws/skills/* ~/.agents/skills/
cp -R packs/icws/skills/* ~/.gemini/config/skills/
```
