# ASIACRYPT skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ASIACRYPT

ASIACRYPT is the IACR general cryptology conference in Asia; the 2026 edition (the 32nd) is in Hong Kong on 7 to 11 December 2026, with Springer LNCS proceedings. A topic for any IACR area conference is a topic for it, and authors pick one of 10 areas: MATH, SYM, MPC, FHE, ADV, PQC, ESI, RWC, QNT or THRY. Submissions are at most 28 pages in LNCS format excluding references and auxiliary supporting material, with page numbers, blind-refereed and anonymous with no acknowledgments, and preprints on ePrint or arXiv are allowed. Supplementary material has no prescribed form or page limit and reviewers need not read it. Review has two rounds, with a first-round cut and a text-based rebuttal letter for the papers that advance, and the PC submission limits and IACR conflict-of-interest policy apply. Authors of accepted papers guarantee the paper will be presented and agree to video recording, sign the IACR copyright form and may submit artifacts for the Available, Functional and Reproduced badges, archived at artifacts.iacr.org. The AI policy follows the ACM policy. The call states no rebuttal length, no talk length and no poster session. The cycle is closed, so the pack gives the 2026 rules.

Call: https://asiacrypt.iacr.org/2026/callforpapers.php

Stored length: At most 28 pages excluding references and auxiliary supporting material, Springer LNCS with page numbers, anonymous. 2026 dates (AoE): submission 21 May 2026, first-round notification 17 July, rebuttal 24 July, final notification 14 August, camera-ready 14 September, artifacts 15 October with notification 30 November, conference 7 to 11 December 2026. Read on 2026-12-15 from the 2026 call and submission pages.

| Skill | What it does |
|---|---|
| [asiacrypt-topic-selection](skills/asiacrypt-topic-selection/) | Use when deciding whether a cryptology result fits Asiacrypt, the IACR general conference, and which of its 10 submission areas to choose: MATH, SYM, MPC, FHE, ADV, PQC, ESI, RWC, QNT or THRY. Based on the 2026 call. Does not judge correctness. |
| [asiacrypt-workflow](skills/asiacrypt-workflow/) | Use when planning an Asiacrypt submission against the 2026 two-round schedule: one deadline, a first-round notification, a text rebuttal for papers that advance, final notification, then camera-ready and optional artifacts. Plans backwards from the dates. Does not write the paper. |
| [asiacrypt-writing-style](skills/asiacrypt-writing-style/) | Use when writing or revising an Asiacrypt paper: an introduction a non-expert can follow, a high-level overview of the arguments and techniques, clear motivation, definitions and proofs a committee can verify in a short window, and the structure the call prescribes. Does not rewrite the paper. |
| [asiacrypt-related-work](skills/asiacrypt-related-work/) | Use when writing or auditing related work for an Asiacrypt submission: citing in the third person, not omitting or masking your own earlier work, handling an ePrint version and responses to earlier IACR reviews, and comparing schemes on assumptions and costs. Does not search the literature. |
| [asiacrypt-experiments](skills/asiacrypt-experiments/) | Use when reporting implementations, benchmarks, cryptanalysis or concrete-security numbers in an Asiacrypt paper: the platform, the code, how the figures were obtained and what the artifact process will later ask for. Does not run experiments. |
| [asiacrypt-reproducibility](skills/asiacrypt-reproducibility/) | Use when making an Asiacrypt paper and its results reproducible: what the call states about review-window verifiability, artifacts for accepted papers, the IACR artifact archive and the three badges, and how to prepare the repository before acceptance. Does not run the artifact. |
| [asiacrypt-supplementary](skills/asiacrypt-supplementary/) | Use when deciding what goes into Asiacrypt supplementary material: the optional clearly marked appendix or separate file, the lack of a page limit, the committee's freedom not to read it, and the invitation to include earlier IACR reviews. Does not pack the paper. |
| [asiacrypt-artifact](skills/asiacrypt-artifact/) | Use when preparing an Asiacrypt artifact for the optional artifact evaluation of accepted papers: submission and notification dates, the three badges, the evaluation aspects, what to bundle for software, hardware and data, and archiving at artifacts.iacr.org. Does not run the artifact. |
| [asiacrypt-submission](skills/asiacrypt-submission/) | Use when auditing the final Asiacrypt PDF: Springer LNCS format, at most 28 pages before the references, page numbers, anonymity with no acknowledgments, fonts, the area choice, the COI declaration and the per-person submission limits. Reports blockers. Does not edit the paper. |
| [asiacrypt-review-process](skills/asiacrypt-review-process/) | Use when anticipating Asiacrypt reviews: the two-round system with a first-round cut, area-based assignment, the conflict-of-interest policy, the rule that reviewers need not read the supplement, and what the call says about the AI policy. The pages give no review form. Does not predict scores. |
| [asiacrypt-author-response](skills/asiacrypt-author-response/) | Use when writing the Asiacrypt rebuttal after the first-round notification: a text-based letter invited only for submissions that advance, due one week after the review comments, answering reviewer questions on correctness, novelty and clarity. The call gives no length limit. Does not decide the outcome. |
| [asiacrypt-camera-ready](skills/asiacrypt-camera-ready/) | Use when preparing an accepted Asiacrypt paper: the LNCS proceedings version of at most 28 pages, the IACR copyright assignment, the guarantee to present and video recording, AI-use disclosure, the 14 September 2026 deadline and the student stipend. The call gives no detailed camera-ready procedure. Does not state one. |
| [asiacrypt-oral](skills/asiacrypt-oral/) | Use when preparing an Asiacrypt talk: the presentation guarantee, video recording of the presentation, student registration waiver for presenting authors and how to plan the talk when the call states no length. Does not set the slot. |
| [asiacrypt-poster](skills/asiacrypt-poster/) | Use when asked about posters at Asiacrypt: the 2026 call and submission pages describe no poster session, so this skill says what is not stated, where to ask, and how to prepare a poster if the organizers announce one. Does not invent a poster track. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/asiacrypt/skills/* ~/.claude/skills/
cp -R packs/asiacrypt/skills/* ~/.agents/skills/
cp -R packs/asiacrypt/skills/* ~/.gemini/config/skills/
```
