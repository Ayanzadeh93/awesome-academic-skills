# ISLPED skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ISLPED

ISLPED is the ACM/IEEE International Symposium on Low Power Electronics and Design; the 2026 edition (the 31st) is on 5 to 7 August 2026. Papers are up to 6 double-column pages plus one page of references only in the ACM conference template on US Letter, reviewed double-blind, under four tracks: technology, circuits and architecture; EDA, systems and software; AI/ML, quantum and emerging hardware; and an industrial design track with the same deadline. Conflicts are defined with a 4-year window for collaboration and shared institution and a lifetime window for advisors and family. A separate Low Power Design Contest takes a 2-page Demo Abstract and requires a live in-person demo of a design completed after 1 January 2024. Regular papers need at least one full registration, and camera-ready instructions are posted separately. The call states no rebuttal, artifact evaluation, AI-use policy, talk length or poster session. The cycle is closed, so the pack gives the 2026 rules.

Call: https://islped.org/2026/call-for-papers/

Stored length: Up to 6 double-column pages plus 1 page of references only, ACM conference template, US Letter, double-blind. 2026 dates (AoE): abstract 11 March, paper 18 March, notification 18 May, design contest 25 May, camera-ready 15 June, conference 5 to 7 August 2026. Read on 2026-12-15 from the 2026 call and home page.

| Skill | What it does |
|---|---|
| [islped-topic-selection](skills/islped-topic-selection/) | Use when deciding whether work fits ISLPED, the ACM/IEEE International Symposium on Low Power Electronics and Design, and which of its tracks to choose: technology, circuits and architecture; EDA, systems and software; AI/ML, quantum and emerging hardware; or the industrial design track. Based on the 2026 call. Does not judge correctness. |
| [islped-workflow](skills/islped-workflow/) | Use when planning an ISLPED submission against the 2026 schedule: abstract, full paper, notification, camera-ready and the design contest, with an extension of two days on the abstract and paper. Plans backwards from the dates. Does not write the paper. |
| [islped-writing-style](skills/islped-writing-style/) | Use when writing an ISLPED paper: a 6-page double-column ACM paper plus one page of references, a power or energy claim backed by measurement or credible modeling, and a framing suited to circuits, architecture, EDA or systems reviewers. Does not rewrite the paper. |
| [islped-related-work](skills/islped-related-work/) | Use when writing related work for an ISLPED submission under double-blind review: anonymous submission, comparison with prior low-power techniques at matched operating points and the conflict definitions that bear on author lists. Does not search the literature. |
| [islped-experiments](skills/islped-experiments/) | Use when planning or reporting ISLPED evaluations: silicon, post-layout and RTL power numbers, circuit simulations, architecture and system models, AI accelerator benchmarks, and the proof of implementation the design contest asks for. Does not run experiments. |
| [islped-reproducibility](skills/islped-reproducibility/) | Use when making an ISLPED paper reproducible: the 2026 call states no reproducibility or artifact requirement, so this skill lists what to document for circuits, EDA flows and accelerators and what the design contest requires. Does not invent a policy. |
| [islped-supplementary](skills/islped-supplementary/) | Use when deciding what extra material accompanies an ISLPED paper: the 2026 call allows 6 pages plus one page of references only and describes no supplementary upload, so the paper must stand alone. Does not trim the paper. |
| [islped-artifact](skills/islped-artifact/) | Use when asked about artifact evaluation at ISLPED: the 2026 call describes none for papers, and the nearest route for a working design is the Low Power Design Contest with a 2-page demo abstract and a mandatory live demo. This skill says what is and is not stated. Does not invent a process. |
| [islped-submission](skills/islped-submission/) | Use when auditing the final ISLPED PDF: ACM conference template on US Letter, up to 6 double-column pages plus one page of references only, double-blind anonymity, an abstract registration and the conflict list. Reports blockers. Does not edit the paper. |
| [islped-review-process](skills/islped-review-process/) | Use when anticipating ISLPED reviews: double-blind review organized by four tracks, the conflict definitions with a 4-year collaboration and institution window, and the industrial design track's emphasis on lessons learnt. The call gives no review form or rebuttal. Does not predict scores. |
| [islped-author-response](skills/islped-author-response/) | Use when asked about an author response at ISLPED: the 2026 call and home page describe none, only notification on 18 May and camera-ready on 15 June. This skill says what is and is not stated and how to prepare the revision. Does not invent a rebuttal. |
| [islped-camera-ready](skills/islped-camera-ready/) | Use when preparing an accepted ISLPED paper: the 15 June 2026 deadline, camera-ready instructions posted separately, ACM/IEEE proceedings, at least one full registration per paper, and the Industrial Design and Design Contest variants. The call gives no final page limit. Does not state one. |
| [islped-oral](skills/islped-oral/) | Use when preparing an ISLPED talk: the 2026 call states no talk length, keynotes are listed on the home page, and the design contest requires a live in-person demo judged on the demo and presentation. Does not set the slot. |
| [islped-poster](skills/islped-poster/) | Use when asked about posters at ISLPED: the 2026 call describes no poster track, and the nearest routes are the Low Power Design Contest demo session and the Women in Technology Showcase listed on the home page. This skill says what is and is not stated. Does not invent a poster track. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/islped/skills/* ~/.claude/skills/
cp -R packs/islped/skills/* ~/.agents/skills/
cp -R packs/islped/skills/* ~/.gemini/config/skills/
```
