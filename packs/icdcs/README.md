# ICDCS skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ICDCS

ICDCS is the IEEE International Conference on Distributed Computing Systems; the 46th edition ran 22 to 25 June 2026 in Seoul. The ICDCS 2027 call could not be read from this environment, so these skills follow the 2026 call and say so. Research papers go to one of twelve tracks, up to eleven pages including figures, tables, appendices and references, in the IEEE two-column 10pt conference template, double-blind, with desk rejection for overlong or small-font papers; the abstract and paper were due on the same day in January. At least one author must attend in person. The call encourages an anonymised repository link and lists no rebuttal, artifact track or talk length. Posters and demos (four pages at 11pt), industry event papers (six pages) and the doctoral consortium (two pages plus a CV) have their own calls and dates.

Call: https://icdcs2026.icdcs.org/calls/call-for-papers/

Stored length: ICDCS 2026: abstract and paper 21 January 2026 (AoE), notification 27 April, camera-ready 14 May, conference 22 to 25 June 2026. Up to 11 pages including references, IEEE two-column 10pt, double-blind, EasyChair, in-person presenter required. Read on 2026-12-15 from the ICDCS 2026 call.

| Skill | What it does |
|---|---|
| [icdcs-topic-selection](skills/icdcs-topic-selection/) | Use when deciding whether work fits ICDCS, the IEEE International Conference on Distributed Computing Systems: twelve technical tracks from edge and mobile computing to distributed algorithms, blockchains, AI/ML-driven systems and real-time computing. Reports fit and track. Does not rank ideas. |
| [icdcs-workflow](skills/icdcs-workflow/) | Use when planning an ICDCS submission backward from the call: abstract and paper due the same day in January, an April notification, a May camera-ready, an in-person presenter and separate dates for posters, demos, industry events and the doctoral consortium. Does not set this year's dates. |
| [icdcs-writing-style](skills/icdcs-writing-style/) | Use when drafting an ICDCS paper: up to eleven pages including figures, tables, appendices and references, in the IEEE two-column format at 10pt, anonymous for double-blind review. The call gives no section or wording rules. Does not write the text. |
| [icdcs-related-work](skills/icdcs-related-work/) | Use when positioning an ICDCS paper: original and unpublished work that is not under concurrent submission, double-blind treatment of your own prior work, and preprints allowed but discouraged with a different title and abstract. Does not choose citations. |
| [icdcs-experiments](skills/icdcs-experiments/) | Use when designing and reporting ICDCS experiments: the call states no evaluation rules, only an encouraged anonymised repository with code, scripts and data. Lists what to report for a distributed-systems claim within eleven pages. Does not run experiments. |
| [icdcs-reproducibility](skills/icdcs-reproducibility/) | Use when preparing ICDCS results for repeatability: the call encourages an anonymised repository link with all source code, scripts and data, and states no checklist or evaluation. Says what to include and how to keep it anonymous. Does not host files. |
| [icdcs-supplementary](skills/icdcs-supplementary/) | Use when deciding what goes beyond ICDCS's eleven pages: the limit includes figures, tables, appendices and references, and the call describes no separate supplementary upload. Says where each kind of content goes. Does not trim the paper. |
| [icdcs-artifact](skills/icdcs-artifact/) | Use when asked about ICDCS artifact evaluation: the call describes none, only an encouraged anonymised repository link. Says what is and is not stated and how to handle code under double-blind review. Does not invent an artifact process. |
| [icdcs-submission](skills/icdcs-submission/) | Use when auditing the final ICDCS PDF: eleven pages including references and appendices, U.S. Letter, IEEE two-column 10pt, double-blind anonymization, and desk rejection for overlong or small-font papers. Reports blockers. Does not edit. |
| [icdcs-review-process](skills/icdcs-review-process/) | Use when anticipating ICDCS reviews: double-blind review by a track-structured program committee, desk rejection for overlong or small-font papers, and no review count, score scale or criteria in the call. Says what is and is not stated. Does not predict scores. |
| [icdcs-author-response](skills/icdcs-author-response/) | Use when answering ICDCS reviews: the call lists no rebuttal or author response, only an April notification and a May camera-ready. Says what is and is not stated. Does not write the response. |
| [icdcs-camera-ready](skills/icdcs-camera-ready/) | Use when preparing an accepted ICDCS paper: author registration first, then the camera-ready upload and IEEE copyright form, eleven pages with no extra pages, and titles and authors identical to the reviewed version. Reports blockers. Does not edit. |
| [icdcs-oral](skills/icdcs-oral/) | Use when preparing an ICDCS talk: an in-person conference where at least one original author presents each accepted paper, with a visa-based substitution request that is not guaranteed. The call states no talk length; the 2026 program used 22-minute slots. Does not set the slot. |
| [icdcs-poster](skills/icdcs-poster/) | Use when preparing an ICDCS poster or demo: a four-page paper at 11pt submitted to a separate poster and demonstration call, with its own April deadline, an author who must present, and up to one best poster and one best demo award. Does not design the poster. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/icdcs/skills/* ~/.claude/skills/
cp -R packs/icdcs/skills/* ~/.agents/skills/
cp -R packs/icdcs/skills/* ~/.gemini/config/skills/
```
