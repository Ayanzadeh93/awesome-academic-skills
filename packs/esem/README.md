# ESEM skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ESEM

ESEM is the International Symposium on Empirical Software Engineering and Measurement, held with ESEIW (Munich, 4 to 9 October 2026). The technical track takes empirical work with strong emphasis on method and validity. Submissions use the Dagstuhl LIPIcs format with up to 17 main pages plus 3 additional pages for the mandatory Data Availability statement, references and acknowledgements (20 in total), a structured abstract (Background, Aims, Method, Results, Conclusions) and a mandatory abstract registration a week before the paper. Review is double-anonymous by at least three PC experts plus a meta-review, along the dimensions significance, novelty, soundness, verifiability and presentation. ESEM is open by default, with artifacts described in the Data Availability section rather than in a separate evaluation track. No author response is described. The 2027 call was not found, so these are the 2026 rules.

Call: https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track

Stored length: Technical track: LIPIcs, 17 main pages plus 3 (20 total), structured abstract, mandatory Data Availability section, double-anonymous, HotCRP. Abstract 11 May 2026, paper 18 May 2026, notification 14 July 2026, camera-ready 17 August 2026. Read on 2026-12-10 from the 2026 call.

| Skill | What it does |
|---|---|
| [esem-topic-selection](skills/esem-topic-selection/) | Use when judging whether a paper belongs at ESEM, the International Symposium on Empirical Software Engineering and Measurement, and whether the technical, emerging results, registered reports, practice or journal-first track fits; or whether ICSE, FSE, EMSE or another venue is better. Does not draft the paper. |
| [esem-workflow](skills/esem-workflow/) | Use when scheduling an ESEM submission: the mandatory abstract a week before the paper, the notification and camera-ready dates, the Data Availability section that needs time, and the on-site presentation condition. Assigns owners and dates. Does not write sections. |
| [esem-writing-style](skills/esem-writing-style/) | Use when writing or tightening an ESEM paper in Dagstuhl LIPIcs format: a structured abstract, 17 main pages plus 3, the research questions and method in plain view, and prose that carries validity. Does not check the template. |
| [esem-related-work](skills/esem-related-work/) | Use when positioning an ESEM paper against empirical software engineering literature under double-anonymous review: prior studies on the same question, replications, evidence syntheses, third-person self-citation and the COPE rule on prior and concurrent publication. Does not run the search. |
| [esem-experiments](skills/esem-experiments/) | Use when designing or auditing the empirical method of an ESEM paper: choosing the method for the question, sampling, instruments, analysis plan, qualitative rigour, effect sizes and validity threats. Does not run the study. |
| [esem-reproducibility](skills/esem-reproducibility/) | Use when making an ESEM paper open by default: the mandatory Data Availability section after the Conclusion, open versus partially open artifacts, a permanent identifier, a README and pipeline, and anonymous submission of artifacts. Does not certify results. |
| [esem-supplementary](skills/esem-supplementary/) | Use when deciding what material goes beyond an ESEM paper: the three additional pages, the mandatory Data Availability section, appendices that count in the main pages and the external replication package. Does not shorten the paper for you. |
| [esem-artifact](skills/esem-artifact/) | Use when preparing the artifacts of an ESEM paper: the call has no separate artifact evaluation track, so artifacts are shared and described through the Data Availability section, with a permanent identifier or a stable link. Does not state badges, which the call does not mention. |
| [esem-submission](skills/esem-submission/) | Use when auditing the final ESEM PDF and HotCRP entry: LIPIcs format, 17 main pages plus 3, a structured abstract, a Data Availability section after the Conclusion, and double-anonymous text and repositories. Reports blockers. Does not edit the paper. |
| [esem-review-process](skills/esem-review-process/) | Use when you want to know how ESEM judges papers: at least three PC reviewers plus a meta-review, double-anonymous, the five review dimensions of significance, novelty, soundness, verifiability and presentation, and desk rejection. Explains from the call and the reviewing page. Does not forecast a decision. |
| [esem-author-response](skills/esem-author-response/) | Use when an ESEM decision arrives and you ask whether a rebuttal exists. The 2026 call describes no author response; this covers what to do instead: read the meta-review, plan the camera-ready, and decide on resubmission. Does not invent a response form. |
| [esem-camera-ready](skills/esem-camera-ready/) | Use when preparing an accepted ESEM paper: camera-ready date, LIPIcs publication with CC BY 4.0, restoring names, the full-participant registration condition and the Data Availability section. Does not state a final page limit, which the call does not give. |
| [esem-oral](skills/esem-oral/) | Use when preparing an ESEM talk on an empirical study: one question and answer, the method on a slide, the evidence with effect sizes, threats to validity, and likely questions about sampling and generality. Does not state a slot length, which the programme sets. |
| [esem-poster](skills/esem-poster/) | Use when designing a poster for ESEM, for an emerging results paper or another track that uses posters: the question, the method at a glance, the headline plot and a spoken tour. Does not assume a board size or which tracks use posters, which the technical call does not state. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/esem/skills/* ~/.claude/skills/
cp -R packs/esem/skills/* ~/.agents/skills/
cp -R packs/esem/skills/* ~/.gemini/config/skills/
```
