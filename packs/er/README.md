# ER skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ER

ER is the international conference on conceptual modeling, its foundations and applications; the 2026 edition (the 45th) is in St. John's, Canada, with the conference on 5 to 8 October 2026 and the theme Conceptual Modeling and Sustainability. Authors choose a full paper of 16 pages or a short paper of 10 pages, references included, in Springer LNCS style, and a mandatory abstract is registered before the paper in EasyChair. Review is double-blind, with repositories and supplementary material anonymized, by at least three program committee members and a meta-review from a program board member. Submissions that are not anonymized, are not in LNCS style or exceed the page limit are desk-rejected, and those not primarily about conceptual modeling are rejected without review. Short papers are also assessed on the potential and feasibility of the work. Other tracks have their own calls: posters and demos (5 pages in CEURART with a one-minute teaser, mandatory presence and a screencast for demos), a single-author doctoral symposium, tutorials, panels and workshops. Selected papers are invited to a Data & Knowledge Engineering special issue. The call states no rebuttal, artifact evaluation, AI-use policy, final page limit or talk length. The cycle is closed, so the pack gives the 2026 rules.

Call: https://er2026.org/cfp.html

Stored length: Full 16 pages, short 10 pages, references included, Springer LNCS, double-blind. 2026 dates (AoE): abstract 12 May (extended from 5 May), paper 19 May (extended from 12 May), notification 14 July, camera-ready 28 July, author registration 9 August, conference 5 to 8 October 2026. Read on 2026-12-15 from the 2026 call and dates pages.

| Skill | What it does |
|---|---|
| [er-topic-selection](skills/er-topic-selection/) | Use when deciding whether work fits ER, the conceptual modeling conference, and whether it is a full paper, a short paper or belongs in the posters and demos, doctoral, tutorial, panel or workshop tracks. Based on the 2026 call and its theme, conceptual modeling and sustainability. Does not judge correctness. |
| [er-workflow](skills/er-workflow/) | Use when planning an ER submission against the 2026 schedule: a mandatory abstract, the paper, notification, camera-ready and author registration, plus the dates of the posters, doctoral, tutorial, panel and workshop tracks. Plans backwards from the dates. Does not write the paper. |
| [er-writing-style](skills/er-writing-style/) | Use when writing an ER paper: the page budget in LNCS style, the difference between a full paper and a short paper, what conceptual modeling work must show, and the checks that avoid desk rejection. Does not rewrite the paper. |
| [er-related-work](skills/er-related-work/) | Use when writing related work for an ER submission under double-blind rules: removing self-references and project names, anonymizing code repositories, and comparing with prior modeling languages, methods and tools. Does not search the literature. |
| [er-experiments](skills/er-experiments/) | Use when planning or reporting the evaluation in an ER paper: case studies, empirical and qualitative studies, comparative and benchmarking studies, tool runs and formal properties, matched to full or short paper expectations. Does not run studies. |
| [er-reproducibility](skills/er-reproducibility/) | Use when making an ER paper reproducible: the call asks only for anonymized code and supplementary material, with no artifact track described. This skill lists what to document and what the call does not state. Does not run the code. |
| [er-supplementary](skills/er-supplementary/) | Use when deciding what extra material accompanies an ER paper: the call mentions anonymized online supplementary material but states no page limit or upload rule, and the page limits include references. Does not trim the paper. |
| [er-artifact](skills/er-artifact/) | Use when asked about an artifact track at ER: the 2026 calls describe none. This skill says what the calls state, what they do not, and what to prepare if you want your tool or model reusable, including the Posters and Demos track for tools. Does not invent an artifact process. |
| [er-submission](skills/er-submission/) | Use when auditing the final ER PDF: Springer LNCS style, 16 pages for a full paper or 10 for a short paper including references, double-blind anonymity with anonymized repositories, and the EasyChair submission. Reports blockers. Does not edit the paper. |
| [er-review-process](skills/er-review-process/) | Use when anticipating ER reviews: double-blind review by at least three program committee members, a meta-review by a program board member, the extra criteria for short papers and the desk-rejection triggers. The call describes no rebuttal. Does not predict scores. |
| [er-author-response](skills/er-author-response/) | Use when asked about an author response at ER: the 2026 call describes no rebuttal phase, only notification on 14 July and camera-ready on 28 July, and offers a second round only in the Doctoral Symposium. This skill says what is and is not stated and how to prepare revisions. Does not invent a rebuttal. |
| [er-camera-ready](skills/er-camera-ready/) | Use when preparing an accepted ER paper: the 28 July 2026 camera-ready date, Springer LNCS proceedings, author registration by 9 August, an in-person presenter and the invitation to a Data & Knowledge Engineering special issue. The call gives no final page limit. Does not state one. |
| [er-oral](skills/er-oral/) | Use when preparing an ER talk: the main-track call states no talk length or schedule, while the posters and demos call requires a one-minute teaser and physical presence, and tutorials run 90 or 180 minutes. Does not set the slot. |
| [er-poster](skills/er-poster/) | Use when preparing an ER poster or demo: the 5-page CEURART paper, due 28 July 2026, with preliminary results, a maturity statement, links and a screencast for demos, a one-minute teaser, mandatory physical presence and best poster and demo awards. Does not design the poster. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/er/skills/* ~/.claude/skills/
cp -R packs/er/skills/* ~/.agents/skills/
cp -R packs/er/skills/* ~/.gemini/config/skills/
```
