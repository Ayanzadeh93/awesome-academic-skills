# RTAS skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about RTAS

RTAS is the IEEE Real-Time and Embedded Technology and Applications Symposium; the 2027 edition (the 33rd) is part of CPS-IoT Week in Boulder, Colorado, on 17 to 20 May 2027. Scope is systems with timing requirements, and a paper must state the timing properties it addresses (work that only makes a system faster on average is out of scope). It has two tracks: Track 1 Systems and Applications, which requires a real implementation or industrial case study with lessons learned, and Track 2 Applied Methodologies and Foundations, which requires a real-system motivating use case and an experimental section. Submissions use IEEEtran 10pt conference format with 11 pages of technical content (12 at camera-ready), double-anonymous review through HotCRP with a firm deadline, a rebuttal limited to clarifications, an optional artifact evaluation for accepted papers, a supplement of at most 600 MB, a generative-AI disclosure in the Acknowledgments and an ORCID iD for every author. At least one author presents in person and pre-recorded video presentations are not permitted. The artifact-evaluation page read was a stub, and a 'BP (Brief Presentation)' deadline is listed without a definition.

Call: https://2027.rtas.org/cfp/

Stored length: IEEEtran 10pt conference, 11 pages of technical content plus acknowledgments and references (12 at camera-ready), double-anonymous on HotCRP. 2027 dates (AoE): submission 5 November 2026 (firm), author response 11-15 January, notification 28 January (tentative), BP deadline 11 February, AE deadline 18 February, camera-ready 30 March, conference 17-20 May 2027. Read on 2026-12-15 from the 2027 call and submission pages.

| Skill | What it does |
|---|---|
| [rtas-topic-selection](skills/rtas-topic-selection/) | Use when deciding whether a result fits RTAS, the IEEE Real-Time and Embedded Technology and Applications Symposium, which of its two tracks to choose and whether the timing properties are explicit enough. Based on the 2027 call. Does not judge the result. |
| [rtas-workflow](skills/rtas-workflow/) | Use when planning an RTAS submission cycle with the 2027 dates as a template: firm deadline 5 November 2026, rebuttal 11-15 January, notification 28 January, camera-ready 30 March, conference 17-20 May. Builds a backward plan. Does not state next edition's dates. |
| [rtas-writing-style](skills/rtas-writing-style/) | Use when drafting or cutting an RTAS paper to 11 pages of technical content in IEEEtran 10pt: state the timing properties up front, motivating real systems, lessons learned or a case study, and an AI disclosure in the Acknowledgments. Based on the 2027 pages. Does not write the paper. |
| [rtas-related-work](skills/rtas-related-work/) | Use when writing related work and checking prior publication for an RTAS paper: original work only, workshop extensions with a DOI needing at least 30 percent new technical material and disclosure, anonymity of self-citations, and positioning against timing-aware work. Does not search the literature. |
| [rtas-experiments](skills/rtas-experiments/) | Use when designing the evaluation of an RTAS paper: a real implementation or industrial case study for Track 1, a real-system use case with an experimental section for Track 2, tail and worst-case timing reported, and simulation or synthetic workloads only when motivated. Does not run the experiments. |
| [rtas-reproducibility](skills/rtas-reproducibility/) | Use when making an RTAS paper repeatable: platform and kernel configuration, task sets and traces, analysis inputs, a package for the optional artifact evaluation and an anonymous supplement uploaded to HotCRP. The call has no checklist. Does not run a checker. |
| [rtas-supplementary](skills/rtas-supplementary/) | Use when preparing the RTAS supplement: code, data sets, proofs and short demo videos as a PDF or a ZIP of at most 600 MB on HotCRP, no identifying URLs, double-anonymous content and no use to bypass the 11-page limit. Based on the 2027 pages. Does not review the content. |
| [rtas-artifact](skills/rtas-artifact/) | Use when deciding on the optional RTAS artifact evaluation for an accepted paper: deadline 18 February 2027, a repeatability package, anonymous GitHub repositories suggested. The pages describe no criteria, badges or committee, so this is limited advice. Does not invent a badge. |
| [rtas-submission](skills/rtas-submission/) | Use when auditing the final RTAS PDF: IEEEtran 10pt conference, 11 pages of technical content with only acknowledgments and references beyond, double-anonymous, AI disclosure in the Acknowledgments, ORCID for each author and the firm deadline. Reports blockers. Does not edit the paper. |
| [rtas-review-process](skills/rtas-review-process/) | Use when anticipating RTAS reviews: double-anonymous review under the TCRTS transparency policy, a possible two-round process with two first-round reviews, reviewers possibly drawn from the authors, and the rebuttal rules. The pages give no review form. Does not predict scores. |
| [rtas-author-response](skills/rtas-author-response/) | Use when the RTAS rebuttal opens, 11-15 January 2027 in this cycle: clarify and correct misunderstandings only, with no new results and no promises for the camera-ready, and which papers receive a rebuttal in a two-round process. Does not state a length limit. |
| [rtas-camera-ready](skills/rtas-camera-ready/) | Use when preparing the RTAS camera-ready due 30 March 2027: up to 12 pages of technical content, acknowledgments and references beyond, ORCID iDs, AI disclosure, IEEE Xplore proceedings and an in-person presenter. Does not state a source or copyright procedure. |
| [rtas-oral](skills/rtas-oral/) | Use when preparing the RTAS talk: in-person presentation by at least one author, no pre-recorded video, papers not presented removed from IEEE Xplore, in Boulder as part of CPS-IoT Week. The pages give no talk length, so the structure is advice. Does not state a duration. |
| [rtas-poster](skills/rtas-poster/) | Use when a RTAS programme asks for a poster. The 2027 pages describe no poster session, and list a BP (Brief Presentation) deadline without defining it, so this gives a one-page layout for a timing result as advice and defers to the organizers. Does not state a poster size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/rtas/skills/* ~/.claude/skills/
cp -R packs/rtas/skills/* ~/.agents/skills/
cp -R packs/rtas/skills/* ~/.gemini/config/skills/
```
