# USENIX ATC skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about USENIX ATC

USENIX ATC is the USENIX Annual Technical Conference on practical computer systems. The pages these skills follow are the 2025 edition (7 to 9 July 2025, Boston, with OSDI '25); the 2026 call page returned 'Page not found', so the next edition's call was not read. Full papers have at most 12 pages and short papers 6 (13 and 7 at camera-ready), in a US letter two-column USENIX format, with unlimited references and appendices. Review is double-blind in multiple rounds with early rejection, a three-day optional rebuttal limited to factual errors and reviewer questions, and conditional acceptance with a shepherd. A deployed systems track uses a limited double-blind process. Submissions need ethics and generative-AI attestations, and released traces, data, code and tools are valued. A separate optional artifact evaluation after acceptance awards Available, Functional and Results Reproduced badges. A talk is 20 minutes in total and accepted-paper authors may present a poster.

Call: https://www.usenix.org/conference/atc25/call-for-papers

Stored length: Full at most 12 pages, short at most 6, camera-ready 13 and 7 excluding references; two-column 10-point US letter; double-blind. 2025 dates: abstract 7 January, paper 14 January (UTC), response 7 to 9 April, notification 25 April, final 3 June, conference 7 to 9 July 2025 in Boston. Read on 2026-12-15 from the 2025 call, instructions, artifact call and presenter pages.

| Skill | What it does |
|---|---|
| [usenix-atc-topic-selection](skills/usenix-atc-topic-selection/) | Use when deciding whether work fits USENIX ATC: practical computer systems with implementations and experimental results, full versus short papers, the deployed systems track and the value placed on artifacts. Reports fit and track. Does not rank ideas. |
| [usenix-atc-workflow](skills/usenix-atc-workflow/) | Use when planning a USENIX ATC submission backward from the call: abstract registration a week before the paper, early rejection, a three-day response window, conditional acceptance with a shepherd and an optional artifact evaluation after notification. Does not set this year's dates. |
| [usenix-atc-writing-style](skills/usenix-atc-writing-style/) | Use when drafting a USENIX ATC paper: the structure of a good submission, an abstract and introduction focused on the difference from what exists, no over-claiming, disclosure of what is and is not implemented, and the generative-AI attestation. Does not write the text. |
| [usenix-atc-related-work](skills/usenix-atc-related-work/) | Use when positioning a USENIX ATC paper: new contributions beyond previous work, how to describe your own earlier or concurrent submissions without breaking anonymity, the different-title rule for preprints and the note about earlier submissions. Does not choose citations. |
| [usenix-atc-experiments](skills/usenix-atc-experiments/) | Use when designing and reporting USENIX ATC evaluations: sound experimental and statistical methods, no misleading benchmarks, disclosure of what is implemented, workloads and traces, and ethics and vulnerability disclosure for experiments with users or data. Does not run experiments. |
| [usenix-atc-reproducibility](skills/usenix-atc-reproducibility/) | Use when making a USENIX ATC paper reproducible: the call's higher value for released traces, data, code and tools, the optional artifact evaluation after acceptance and the Zenodo-style archive the artifact call prefers. Does not host files. |
| [usenix-atc-supplementary](skills/usenix-atc-supplementary/) | Use when deciding what goes in USENIX ATC appendices and extra pages: 12 pages for full and 6 for short submissions including figures and footnotes, unlimited references and appendices that the PC may skip, and the one extra page at camera-ready. Does not trim the paper. |
| [usenix-atc-artifact](skills/usenix-atc-artifact/) | Use when preparing USENIX ATC artifact evaluation: optional evaluation of accepted papers with three badges (Available, Functional, Results Reproduced), single-blind review in two phases, a README with a 30-minute getting-started section, accepted formats and a two-page artifact appendix. Does not package code. |
| [usenix-atc-submission](skills/usenix-atc-submission/) | Use when auditing the final USENIX ATC PDF: US letter, two columns in a 7 by 9 inch block, 10-point type on 12-point leading, 12 or 6 pages, numbered pages, hyperlinked references, double-blind anonymity, the deployed-track exception and the AI attestation. Reports blockers. Does not edit. |
| [usenix-atc-review-process](skills/usenix-atc-review-process/) | Use when anticipating USENIX ATC reviews: multi-round double-blind review on relevance, novelty, technical merit, correctness and clarity, early rejection, confidentiality, the conflict-of-interest definition, the ban on contacting PC members and conditional acceptance with a shepherd. Does not predict scores. |
| [usenix-atc-author-response](skills/usenix-atc-author-response/) | Use when writing a USENIX ATC rebuttal: a three-day optional window limited to correcting factual errors and answering reviewer questions, with no new experiments, no post-submission work and no promises of future work. Does not write the response. |
| [usenix-atc-camera-ready](skills/usenix-atc-camera-ready/) | Use when preparing an accepted USENIX ATC paper: shepherd review, 13 pages for full and 7 for short papers, embedded fonts, OCR, no page numbers, HotCRP certification of title, authors and abstract, consent to publish and the optional two-page artifact appendix. Reports blockers. Does not edit. |
| [usenix-atc-oral](skills/usenix-atc-oral/) | Use when preparing a USENIX ATC talk: 20 minutes in total with 15 recommended for the talk, one author presenting in person, 16:9 slides saved locally, no laptop provided and the slide PDF emailed afterward. Does not write the talk. |
| [usenix-atc-poster](skills/usenix-atc-poster/) | Use when preparing a USENIX ATC poster: accepted-paper authors may present a poster at the evening session by filling a request form, the 2025 session was on 8 July, and the poster instruction page was not read. Says what is and is not stated. Does not design the poster. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/usenix-atc/skills/* ~/.claude/skills/
cp -R packs/usenix-atc/skills/* ~/.agents/skills/
cp -R packs/usenix-atc/skills/* ~/.gemini/config/skills/
```
