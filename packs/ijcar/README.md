# IJCAR skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about IJCAR

IJCAR is the International Joint Conference on Automated Reasoning, formed biannually from CADE, FroCoS and TABLEAUX; IJCAR 2026 was held in Lisbon on 26 to 29 July 2026 as part of FLoC. The only readable source is the IJCAR 2026 page on the TABLEAUX site, which gives the topic sentence, program chairs (Armin Biere, Carsten Lutz, Sara Negri), invited speakers and dates: abstract 6 February, paper 13 (printed with 15) February, rebuttal 30 to 31 March, notification 14 April, camera-ready 15 June 2026. It states no template, page limit, anonymity, review criteria, artifact, talk or poster rule, and the official FLoC page is a JavaScript shell, so this is a thin pack that says what to confirm in the full call.

Call: https://tableaux-conf.github.io/web/ijcar-2026

Stored length: IJCAR 2026: abstract 6 February, paper 13 February (page also prints 15 February), rebuttal 30 to 31 March, notification 14 April, camera-ready 15 June, conference 26 to 29 July 2026, Lisbon (FLoC). No template, page limit or review rules on the page. Read on 2026-12-15 from the TABLEAUX site page.

| Skill | What it does |
|---|---|
| [ijcar-topic-selection](skills/ijcar-topic-selection/) | Use when deciding whether work fits IJCAR, the joint conference on automated reasoning formed from CADE, FroCoS and TABLEAUX: automated or interactive logical reasoning, with research papers and system descriptions. Reports fit. Does not judge quality. |
| [ijcar-workflow](skills/ijcar-workflow/) | Use when planning an IJCAR submission backward from the page's dates: abstract a week before the paper, a two-day rebuttal in late March, April notification and a June camera-ready for a July conference. Does not set this year's dates. |
| [ijcar-writing-style](skills/ijcar-writing-style/) | Use when drafting an IJCAR paper: the page states no template, page limit or style rule, so this lists what to confirm in the full call and a structure for logic and system papers. Does not write the text. |
| [ijcar-related-work](skills/ijcar-related-work/) | Use when positioning an IJCAR paper: the page asks for original research and states no overlap or dual-submission policy, so this lists what to confirm and how to relate work across CADE, FroCoS and TABLEAUX. Does not choose citations. |
| [ijcar-experiments](skills/ijcar-experiments/) | Use when presenting IJCAR evidence: the page solicits evaluations of working systems and states no evaluation rule, so this lists what to report for proofs, calculi and system benchmarks. Lists what to report. Does not run experiments. |
| [ijcar-reproducibility](skills/ijcar-reproducibility/) | Use when preparing IJCAR results for checking: the page states no reproducibility or availability rule, so this lists what to release for proofs and systems and what to ask the chairs. Does not host files. |
| [ijcar-supplementary](skills/ijcar-supplementary/) | Use when deciding what goes beyond the IJCAR page limit: the page states no limit, appendix or supplement rule, so this says to confirm it in the full call before moving proofs out. Does not trim the paper. |
| [ijcar-artifact](skills/ijcar-artifact/) | Use when asked about IJCAR artifact evaluation: the page describes none. Says what is and is not stated and what to ask the program chairs. Does not invent an artifact process. |
| [ijcar-submission](skills/ijcar-submission/) | Use when auditing the final IJCAR PDF: the page states no template, page limit or anonymity rule, so this sweep reports pages, fonts and unresolved markers and lists what to confirm in the full call. Reports blockers. Does not edit. |
| [ijcar-review-process](skills/ijcar-review-process/) | Use when anticipating IJCAR reviews: the page names three program chairs and a rebuttal before notification, and states no criteria, number of reviewers, anonymity or score scale. Says what is and is not stated. Does not predict scores. |
| [ijcar-author-response](skills/ijcar-author-response/) | Use when answering IJCAR reviews: the page lists a rebuttal on 30 to 31 March 2026 and states no length or format rule. Says what is and is not stated. Does not write the response. |
| [ijcar-camera-ready](skills/ijcar-camera-ready/) | Use when preparing an accepted IJCAR paper: the page gives a 15 June camera-ready date and states no template, page extension, copyright or registration rule. Reports blockers. Does not edit. |
| [ijcar-oral](skills/ijcar-oral/) | Use when preparing an IJCAR talk: the page names the conference dates, venue and invited speakers and states no talk length, format or presenter rule. Says what is and is not stated. Does not set the slot. |
| [ijcar-poster](skills/ijcar-poster/) | Use when asked about posters at IJCAR: the page describes no poster session, abstract or deadline. Says what is and is not stated. Does not invent a poster process. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/ijcar/skills/* ~/.claude/skills/
cp -R packs/ijcar/skills/* ~/.agents/skills/
cp -R packs/ijcar/skills/* ~/.gemini/config/skills/
```
