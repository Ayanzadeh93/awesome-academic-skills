# BPM skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about BPM

BPM is the International Conference on Business Process Management. The 2026 call splits it into three tracks with their own chairs, program committees and criteria: Foundations, Engineering and Management. Each paper goes to exactly one track. Papers are at most 16 pages including references and appendices in Springer LNCS, submitted through EasyChair, and review is double-blind including the PDF metadata. The review form asks whether research artifacts and datasets are available, and accepted papers with a DOI archive receive an Artifacts Available badge. Moderate, disclosed use of large language models is allowed. Papers below the main-conference bar may be invited to the BPM Forum (LNBIP). Only the 2026 call was read, which describes no author response, camera-ready page limit or talk length.

Call: https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/

Stored length: Springer LNCS, at most 16 pages including references and appendices, three tracks (Foundations, Engineering, Management), double-blind, EasyChair. 2026 dates: abstract 6 March, paper 20 March, notification 12 May, camera-ready 13 June (AoE). Read on 2026-12-14 from the 2026 call.

| Skill | What it does |
|---|---|
| [bpm-topic-selection](skills/bpm-topic-selection/) | Use when deciding which BPM track fits a paper: Foundations, Engineering or Management, each with its own criteria, chair and program committee. Maps a contribution to the track's stated tests and audience. Based on the 2026 call. Does not judge whether the idea is good. |
| [bpm-workflow](skills/bpm-workflow/) | Use when planning a BPM submission cycle with the 2026 dates (abstract 6 March, paper 20 March, notification 12 May, camera-ready 13 June) as a template, including track choice, anonymisation and the open-science link requirement. Does not state next year's dates. |
| [bpm-writing-style](skills/bpm-writing-style/) | Use when drafting a BPM paper: the required opening abstract content, track-specific voice, third-person self-citation, acknowledgments omitted at submission and moderate, disclosed use of large language models. Based on the 2026 call. Does not rewrite prose for you. |
| [bpm-related-work](skills/bpm-related-work/) | Use when writing or auditing related work for a BPM paper across three tracks and three communities, process mining and modelling, information systems and management research, and formal methods. Positions against the state of the art as the call requires. Does not claim a complete survey. |
| [bpm-experiments](skills/bpm-experiments/) | Use when designing or auditing the evaluation of a BPM paper: the Engineering track's rigorous and reproducible empirical evaluation with threats to validity, Foundations papers where empirical evaluation is optional, and Management studies with their own methods. Does not run studies. |
| [bpm-reproducibility](skills/bpm-reproducibility/) | Use when making a BPM paper reproducible under the conference's open science principles: artifact links in the manuscript, the reviewer form item on availability, the explanation if you cannot share, public repositories with licences and the Artifacts Available badge. Does not promise the badge. |
| [bpm-supplementary](skills/bpm-supplementary/) | Use when deciding what goes in the BPM paper and what goes in linked supplementary material, given a 16-page limit that includes references and appendices and the call's requirement to link artifacts and anonymise supplements. Does not allow extra pages, since the call gives none. |
| [bpm-artifact](skills/bpm-artifact/) | Use when preparing a BPM artifact: the call has no artifact-evaluation committee, but asks for artifact links in the manuscript and awards an Artifacts Available badge for DOI-archived artifacts in the camera-ready. Covers prototypes, datasets and study instruments. Does not claim a Functional or Reusable badge. |
| [bpm-submission](skills/bpm-submission/) | Use when auditing the final BPM PDF and EasyChair entry: LNCS format, 16 pages including references and appendices, double-blind text and PDF metadata, one track, the data availability link and the student-paper mark. Reports blockers. Does not edit the paper. |
| [bpm-review-process](skills/bpm-review-process/) | Use when you need to know how a BPM paper is reviewed: three tracks with separate chairs and program committees, double-blind review, the artifact-availability item in the review form, the BPM Forum route and awards. States what the call does not say. Does not predict outcomes. |
| [bpm-author-response](skills/bpm-author-response/) | Use when a BPM decision arrives and you ask whether a rebuttal exists. The 2026 call describes no author response, so this covers reading the reviews, the BPM Forum invitation, revising for camera-ready and contacting the chairs. Does not invent a response form. |
| [bpm-camera-ready](skills/bpm-camera-ready/) | Use when preparing the BPM camera-ready: Springer LNCS proceedings, identity restored, the Artifacts Available badge for a DOI archive, an author registered to present and the BPM Forum route. Does not state a final page limit, which the call does not give. |
| [bpm-oral](skills/bpm-oral/) | Use when preparing a BPM talk for an accepted or Forum paper: one author must present, the audience differs by track, and a student author presents for the best student paper. Does not state a talk length, which the call does not give. |
| [bpm-poster](skills/bpm-poster/) | Use when making a poster for BPM, whether in a poster session of the programme or for a Forum paper. One claim, one process picture, a spoken tour and a QR code to the archive. The 2026 research call describes no poster track, so follow the programme. Does not assume a board size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/bpm/skills/* ~/.claude/skills/
cp -R packs/bpm/skills/* ~/.agents/skills/
cp -R packs/bpm/skills/* ~/.gemini/config/skills/
```
