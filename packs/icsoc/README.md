# ICSOC skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ICSOC

ICSOC is the International Conference on Service-Oriented Computing; the 2026 edition (the 24th) is in Lodz, Poland, on 1 to 4 December 2026. Papers must show a clear contribution to its four focus areas (technology basics and trends, AI for services, cloud continuum and smart environments, emerging technologies), and authors pick up to two. Initial submissions are 10 to 15 pages including references in Springer LNCS, double-blind, and accepted full papers may be up to 15 pages and short papers 8. An early round with outcomes of accept, minor revision, major revision or reject lets revised papers return with an appendix of at most 2 pages on reviewer comments, while the regular round has a hard deadline and final decisions. Authors give an Artifact Availability and Reproducibility Statement at submission, and accepted papers may submit an exactly 6-page artifact paper to an Artifact Evaluation track for Open or Verified Artifacts recognition. At least one author attends and presents each accepted paper. Industry, Demos and Resources and PhD Symposium tracks have their own calls. The call states no rebuttal, AI-use policy, talk length or poster session. The cycle is closed, so the pack gives the 2026 rules.

Call: https://icsoc2026.it.p.lodz.pl/call-research-papers.html

Stored length: Initial submission 10 to 15 pages including references, Springer LNCS, double-blind; accepted full papers up to 15 pages, short papers up to 8. 2026 dates (AoE): early round 10 May with notification 25 June; regular abstract 12 July and paper 19 July (hard deadline); final notification 18 September; camera-ready 27 September; registration 4 October; artifact paper 5 October; conference 1 to 4 December 2026. Read on 2026-12-15 from the 2026 call pages.

| Skill | What it does |
|---|---|
| [icsoc-topic-selection](skills/icsoc-topic-selection/) | Use when deciding whether work fits ICSOC, the International Conference on Service-Oriented Computing, which of its four focus areas to choose and whether it belongs in the research, industry, demos and resources or PhD symposium track. Based on the 2026 calls. Does not judge correctness. |
| [icsoc-workflow](skills/icsoc-workflow/) | Use when planning an ICSOC submission against the 2026 two-route schedule: an early round with revision, or the regular round with a hard deadline, then notification, camera-ready, registration and the optional artifact paper. Plans backwards from the dates. Does not write the paper. |
| [icsoc-writing-style](skills/icsoc-writing-style/) | Use when writing an ICSOC paper: an LNCS paper of 10 to 15 pages including references at submission, a clear service-computing contribution, and an appendix of up to 2 pages on reviewer comments for revised early submissions. Does not rewrite the paper. |
| [icsoc-related-work](skills/icsoc-related-work/) | Use when writing related work for an ICSOC submission under double-blind review: third-person self-citation, no identity in links or figures, non-archival preprints allowed, and positioning against service-oriented computing literature. Does not search the literature. |
| [icsoc-experiments](skills/icsoc-experiments/) | Use when designing or reporting ICSOC evaluations: service workloads, cloud, edge and IoT testbeds, case studies and industry evidence, with the reproducibility statement the submission form asks for. Does not run experiments. |
| [icsoc-reproducibility](skills/icsoc-reproducibility/) | Use when making an ICSOC paper reproducible: the Artifact Availability and Reproducibility Statement at submission, public sharing of data and code, the anonymous repository link and the later Artifact Evaluation track with Open and Verified Artifacts recognition. Does not run the artifact. |
| [icsoc-supplementary](skills/icsoc-supplementary/) | Use when deciding what extra material accompanies an ICSOC paper: an anonymous repository link that reviewers need not read, the 2-page revision appendix for early submissions and the page range that includes references. Does not trim the paper. |
| [icsoc-artifact](skills/icsoc-artifact/) | Use when preparing the ICSOC Artifact Evaluation paper for an accepted paper: an exactly 6-page LNCS paper titled "Artifact for ...", a Zenodo-style repository, instructions and licensing, Open Artifacts or Verified Artifacts recognition and the 2026 dates. Does not run the artifact. |
| [icsoc-submission](skills/icsoc-submission/) | Use when auditing the final ICSOC PDF: Springer LNCS, 10 to 15 pages including references, double-blind with no identity in text, figures, photos or links, EasyChair submission, up to two focus areas and the reproducibility statement. Reports blockers. Does not edit the paper. |
| [icsoc-review-process](skills/icsoc-review-process/) | Use when anticipating ICSOC reviews: double-blind review, outcomes of an early round, a final regular-round decision with no resubmission, desk rejection, the reproducibility statement taken into account by reviewers, and an emphasis on service-computing contribution. The call gives no review form. Does not predict scores. |
| [icsoc-author-response](skills/icsoc-author-response/) | Use when responding to ICSOC early-round reviews: a minor or major revision decision means revising and resubmitting with an appendix of at most 2 pages describing how the reviewers' comments were addressed, and a rejection allows a substantially revised regular submission. No rebuttal text is described. Does not decide the outcome. |
| [icsoc-camera-ready](skills/icsoc-camera-ready/) | Use when preparing an accepted ICSOC paper: full papers up to 15 pages and short papers at most 8, Springer LNCS camera-ready instructions, an identified presenting author registered by the camera-ready date, and LNCS proceedings. Does not state AI or copyright procedures that the call omits. |
| [icsoc-oral](skills/icsoc-oral/) | Use when preparing an ICSOC talk: at least one author must attend and present each accepted paper, the call states no talk length, and demos need a video of at most 5 minutes with a Best Demonstration Award. Does not set the slot. |
| [icsoc-poster](skills/icsoc-poster/) | Use when asked about posters at ICSOC: the 2026 calls describe research, industry, demos and resources, PhD symposium and artifact tracks but no poster session. This skill says what is not stated, what the nearest tracks require and where to ask. Does not invent a poster track. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/icsoc/skills/* ~/.claude/skills/
cp -R packs/icsoc/skills/* ~/.agents/skills/
cp -R packs/icsoc/skills/* ~/.gemini/config/skills/
```
