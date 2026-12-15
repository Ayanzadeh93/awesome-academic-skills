# ALENEX skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ALENEX

ALENEX is the SIAM Symposium on Algorithm Engineering and Experiments, held jointly with SODA and SOSA. The call these skills follow is the 2026 edition (Vancouver, 11 to 12 January 2026) from EasyChair, because the siam.org conference page could not be read. It wants original work in the design, implementation and experimental evaluation of algorithms and data structures, with an extensive experimental analysis of nontrivial results. A submission is a PDF in the SIAM double-column macro of at most 10 pages excluding title and abstract, references and a clearly marked appendix; review is lightweight double-blind; results must be reproducible and verifiable with software and data linked anonymously. Accepted papers have 12 pages including title and abstract plus unlimited references, may join voluntary artifact evaluation for SIAM availability and reproducibility badges, and the best 2 to 3 may be invited to Algorithmica. The call states no rebuttal, talk length or poster format.

Call: https://easychair.org/cfp/ALENEX26

Stored length: At most 10 pages excluding front matter, references and a marked appendix; camera-ready 12 pages including title and abstract; SIAM double-column macro; lightweight double-blind. 2025 dates (AoE): abstract and paper 23 July, notification 30 August, artifact submission 6 September, artifact notification 8 October, camera-ready 15 October; symposium 11 to 12 January 2026, Vancouver. Read on 2026-12-15 from the 2026 EasyChair call.

| Skill | What it does |
|---|---|
| [alenex-topic-selection](skills/alenex-topic-selection/) | Use when deciding whether work fits ALENEX: the call wants design, implementation and experimental evaluation of algorithms and data structures, ideally bridging theory and practice, plus methodology papers on experimental standards. Reports fit against the topic list. Does not rank ideas. |
| [alenex-workflow](skills/alenex-workflow/) | Use when planning an ALENEX submission backward from the call: one July deadline for abstract and paper, notification in late August, the artifact evaluation window for accepted papers and the October camera-ready date. Does not set this year's dates. |
| [alenex-writing-style](skills/alenex-writing-style/) | Use when drafting an ALENEX paper: the required order of problem statement, results summary and comparison with related work, clarity for experts and non-experts, third-person self-reference and pointers into the appendix. Does not write the text. |
| [alenex-related-work](skills/alenex-related-work/) | Use when positioning an ALENEX paper: a clear comparison with related work early in the body, anonymous third-person self-citation, prior-result rules for earlier conference and journal versions, and baselines that reviewers can verify. Does not choose citations. |
| [alenex-experiments](skills/alenex-experiments/) | Use when designing and reporting ALENEX experiments: the call asks for an extensive experimental analysis of nontrivial results with all details needed to verify them, reproducible and verifiable implementations, and software and data in a reviewer-accessible repository. Does not run experiments. |
| [alenex-reproducibility](skills/alenex-reproducibility/) | Use when preparing ALENEX results for verification: reproducible and verifiable results, an anonymous repository link, a statement of what stays public, the optional artifact evaluation for accepted papers and the full-version rule for material beyond 12 pages. Does not host code. |
| [alenex-supplementary](skills/alenex-supplementary/) | Use when deciding what goes in an ALENEX appendix: proofs and experimental details beyond 10 pages, clearly marked, read at the committee's discretion and not published, so the paper must stand without it. Does not trim the paper. |
| [alenex-artifact](skills/alenex-artifact/) | Use when preparing ALENEX artifact evaluation: voluntary evaluation for accepted papers, a September submission and October notification in 2025, a separate committee, SIAM availability and reproducibility badges, and the effect on journal invitations. Does not package code. |
| [alenex-submission](skills/alenex-submission/) | Use when auditing the final ALENEX PDF: the double-column macro, 10 pages excluding front matter, references and a marked appendix, no author names or affiliations, third-person self-citation, anonymous links, journal status on the front page and the EasyChair upload. Reports blockers. Does not edit. |
| [alenex-review-process](skills/alenex-review-process/) | Use when anticipating ALENEX reviews: lightweight double-blind review by committee members and subreviewers, evaluation of validity, quality and relevance, conflict declaration at registration and the absence of a stated rebuttal. Does not predict scores. |
| [alenex-author-response](skills/alenex-author-response/) | Use when asked about an author response at ALENEX: the call describes none, only notification in late August and final-version instructions for accepted papers. Says what is and is not stated. Does not invent a rebuttal. |
| [alenex-camera-ready](skills/alenex-camera-ready/) | Use when preparing an accepted ALENEX paper: the same double-column macro, title and abstract folded into the body, 12 pages including them then unlimited references, a public full version for material that does not fit, and the artifact evaluation option. Reports blockers. Does not edit. |
| [alenex-oral](skills/alenex-oral/) | Use when preparing an ALENEX talk: the call states no talk length, format or remote policy, only that the symposium runs jointly with SODA and SOSA. Says what is and is not stated and gives a plan for a talk. Does not set the slot. |
| [alenex-poster](skills/alenex-poster/) | Use when asked about a poster at ALENEX: the 2026 call describes no poster track or poster format. Says what is and is not stated and points to the program for any poster session. Does not invent a poster process. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/alenex/skills/* ~/.claude/skills/
cp -R packs/alenex/skills/* ~/.agents/skills/
cp -R packs/alenex/skills/* ~/.gemini/config/skills/
```
