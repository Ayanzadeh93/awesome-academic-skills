# ITC skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ITC

ITC is the IEEE International Test Conference on the electronic test of devices, boards and systems; the 2027 edition is on 10 to 15 October 2027 in San Antonio, Texas, and the 2026 call is also used for comparison. A submission names every author with affiliation and e-mail and has one or two topics, a complete paper of up to 10 pages and an abstract of 100 words or fewer, with regular papers of 6 to 10 pages and short industrial practice papers of 3 to 5 pages including references on the authors page. The selection is competitive and based on status, contribution, novelty and significance, simultaneous submissions are summarily rejected and AI-focused papers may add an appendix of up to 6 pages. New in 2027 is a track on co-packaged optics and optical I/O, alongside tracks on large AI systems and AI for test. Poster proposals of two pages are due in July, and slides are delivered in .pptx at least three hours before the session. The calls mention no blind review, rebuttal, artifact evaluation, AI-use policy, camera-ready date or talk length.

Call: https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf

Stored length: Up to 10 pages and an abstract of 100 words or fewer; regular 6 to 10 pages and short industrial 3 to 5 pages including references; IEEE templates; author names on the submission. 2027 dates: title and abstract 5 March 2027, final PDF 9 April, notification 1 June, posters 9 July with notification 23 July, conference 10 to 15 October 2027. Read on 2026-12-15 from the 2027 call and the authors page.

| Skill | What it does |
|---|---|
| [itc-topic-selection](skills/itc-topic-selection/) | Use when deciding whether work fits ITC, the IEEE International Test Conference, which topic and track to name, and whether it is a regular paper, a short industrial practice paper or a poster. Based on the 2027 call and the 2026 call. Does not judge correctness. |
| [itc-workflow](skills/itc-workflow/) | Use when planning an ITC submission against the 2027 schedule: title and abstract first, the final PDF a month later, notification in June, posters in July, and the 2026 dates for comparison. Plans backwards from the dates. Does not write the paper. |
| [itc-writing-style](skills/itc-writing-style/) | Use when writing an ITC paper: up to 10 pages, an abstract of 100 words or fewer, a clear statement of the work's status, contribution, novelty and significance, the competitive selection and the short industrial practice form. Does not rewrite the paper. |
| [itc-related-work](skills/itc-related-work/) | Use when writing related work for an ITC submission: the calls require author names and affiliations and state no blind-review rule, so no anonymization is stated. This skill lists what to compare and what the calls say about novelty and duplicate submission. Does not search the literature. |
| [itc-experiments](skills/itc-experiments/) | Use when planning or reporting ITC results: silicon and production evidence, fault coverage and test time against a baseline, diagnosis and yield data, AI-for-test evaluation and the industrial case study form. The calls set no experimental rule. Does not run experiments. |
| [itc-reproducibility](skills/itc-reproducibility/) | Use when documenting an ITC paper for repeatability: the 2026 and 2027 calls state no reproducibility, artifact or data-sharing requirement, so this skill lists what to record for test flows and what the calls do say about AI-focused appendices. Does not invent a policy. |
| [itc-supplementary](skills/itc-supplementary/) | Use when deciding what extra material accompanies an ITC paper: the call allows an appendix of up to 6 pages only for AI-focused papers, lengths on the authors page include references, and no other supplement is described. Does not trim the paper. |
| [itc-artifact](skills/itc-artifact/) | Use when asked about an artifact track at ITC: the 2026 and 2027 calls describe none. This skill says what is and is not stated and points to the poster and AI User Forum routes for practice material. Does not invent an artifact process. |
| [itc-submission](skills/itc-submission/) | Use when auditing the final ITC PDF: IEEE template, up to 10 pages, an abstract of 100 words or fewer, author names, affiliations and e-mail on the submission, one or two topics, the AI appendix of up to 6 pages and the EasyChair upload. Reports blockers. Does not edit the paper. |
| [itc-review-process](skills/itc-review-process/) | Use when anticipating ITC reviews: a competitive selection process judged on status, contribution, novelty and significance, rejection of simultaneous submissions, and no stated rebuttal or blind-review rule. The calls give no review form. Does not predict scores. |
| [itc-author-response](skills/itc-author-response/) | Use when asked about an author response at ITC: the 2026 and 2027 calls describe none, only notification and the later steps for IEEE Xplore inclusion sent directly to authors. This skill says what is and is not stated. Does not invent a rebuttal. |
| [itc-camera-ready](skills/itc-camera-ready/) | Use when preparing an accepted ITC paper: the IEEE Xplore approval steps sent directly to authors, IEEE-approved templates, the slides delivered on site and the absence of a stated camera-ready date or final page limit in the calls. Does not state them. |
| [itc-oral](skills/itc-oral/) | Use when preparing an ITC talk: slides in .pptx collected on site at least three hours before the session, no talk length stated in the calls, and the program for the week. Does not set the slot. |
| [itc-poster](skills/itc-poster/) | Use when preparing an ITC poster: 2027 poster proposals of two pages for late-breaking results due 9 July, the 2026 authors page with regular posters of a 1 to 4 page abstract in the exhibit hall, the AI User Forum and the rule that a poster does not block a later paper. Does not design the poster. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/itc/skills/* ~/.claude/skills/
cp -R packs/itc/skills/* ~/.agents/skills/
cp -R packs/itc/skills/* ~/.gemini/config/skills/
```
