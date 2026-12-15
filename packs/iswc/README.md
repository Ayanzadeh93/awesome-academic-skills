# ISWC skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ISWC

ISWC is the International Semantic Web Conference. The ISWC 2026 call pages are a JavaScript shell that could not be read, so these skills follow the ISWC 2024 Call for Research Track Papers, the latest full call readable, and say 'these are the 2024 rules' throughout. From the ISWC 2026 publicity post they add only that there are Research, Resource and In-Use tracks and that the 2026 abstract and paper dates were 2 and 7 May (AoE). The 2024 research track is dual anonymous, 15 pages excluding references in Springer LNCS (PDF or HTML), with a mandatory abstract, a mandatory Supplemental Material Statement that reviewers evaluate, at least three reviewers plus a senior meta-review, a rebuttal before discussion, and rejection without review for dual track submission. The research-track call has no artifact, talk-length or poster rule.

Call: https://iswc.umbc.edu/call-for-research-track-papers/

Stored length: 2024 rules: abstract 10 April, paper 17 April, rebuttal 3 to 6 June, notification 27 June, camera-ready 31 July 2024 (AoE); 2026 abstract 2 May and paper 7 May (AoE) from the publicity post. 15 pages excluding references, Springer LNCS, dual anonymous, Supplemental Material Statement required, EasyChair. Read on 2026-12-15 from the ISWC 2024 research-track call.

| Skill | What it does |
|---|---|
| [iswc-topic-selection](skills/iswc-topic-selection/) | Use when deciding whether work fits ISWC and which track to send it to: Research, Resource or In-Use. Reports fit to the Semantic Web area, the explicit Semantic Web application statement and desk-rejection risk. These are the 2024 rules. Does not judge quality. |
| [iswc-workflow](skills/iswc-workflow/) | Use when planning an ISWC research-track submission backward: a mandatory abstract a week before the paper, a rebuttal before reviewer discussion, then notification and camera-ready in summer. The 2024 dates and the 2026 abstract and paper dates are listed. Does not set this year's dates. |
| [iswc-writing-style](skills/iswc-writing-style/) | Use when drafting an ISWC research paper: English, up to 15 pages excluding references in Springer LNCS style as PDF or HTML, clear claims and limits, a Supplemental Material Statement and metadata links. These are the 2024 rules. Does not write the text. |
| [iswc-related-work](skills/iswc-related-work/) | Use when positioning an ISWC paper: grounding in the literature is a review criterion, own work is cited in third person, and the prior-publication rule bars work under review, published or accepted elsewhere, with workshop papers allowed if rights remain. These are the 2024 rules. Does not choose citations. |
| [iswc-experiments](skills/iswc-experiments/) | Use when designing and reporting ISWC evidence: reviewers score technical soundness and rigor and reproducibility including evaluation, so claims need matched evidence, assumptions and limits. Lists what to report. These are the 2024 rules. Does not run experiments. |
| [iswc-reproducibility](skills/iswc-reproducibility/) | Use when writing the ISWC Supplemental Material Statement: a mandatory statement at the end of the submission pointing to datasets, queries, code, proofs and configuration, with a justification where resources cannot be shared, evaluated by reviewers. These are the 2024 rules. Does not host files. |
| [iswc-supplementary](skills/iswc-supplementary/) | Use when preparing ISWC supplemental material: a zip uploaded to EasyChair within a 100 MB total or an anonymized repository link, with a main paper that must stand on its own and reviewers not obliged to read the supplement. These are the 2024 rules. Does not trim the paper. |
| [iswc-artifact](skills/iswc-artifact/) | Use when asked about ISWC artifacts: the research-track call has no artifact-evaluation or badge process, and relies on the Supplemental Material Statement that reviewers check. Says what is and is not stated, and points to the Resource track name. These are the 2024 rules. Does not invent an artifact process. |
| [iswc-submission](skills/iswc-submission/) | Use when auditing the final ISWC PDF: dual anonymous format with no authors on page one, anonymized file name and properties, 15 pages excluding references in LNCS, a Supplemental Material Statement, and an abstract registered first. Reports blockers before desk rejection. These are the 2024 rules. Does not edit. |
| [iswc-review-process](skills/iswc-review-process/) | Use when anticipating ISWC reviews: at least three committee members plus a senior meta-review, seven named criteria, dual anonymous review, desk rejection for scope or missing criteria, and a rebuttal before discussion. These are the 2024 rules. Does not predict scores. |
| [iswc-author-response](skills/iswc-author-response/) | Use when answering ISWC reviews: a rebuttal period before the reviewer discussion, considered by the senior committee and chairs, with the 2024 window of 3 to 6 June and no length rule in the call. Does not write the response. |
| [iswc-camera-ready](skills/iswc-camera-ready/) | Use when preparing an accepted ISWC paper: add authors and acknowledgments back, provide semantic annotations, publish supplemental material in a repository, register and present. The 2024 camera-ready date was 31 July. These are the 2024 rules. Reports blockers. Does not edit. |
| [iswc-oral](skills/iswc-oral/) | Use when preparing an ISWC talk: the research-track call requires at least one author to register and present, and states no talk length, format or remote-presentation rule. Says what is and is not stated. These are the 2024 rules. Does not set the slot. |
| [iswc-poster](skills/iswc-poster/) | Use when asked about posters at ISWC: the research-track call describes no poster session or poster abstract, and other tracks have their own calls that were not readable. Says what is and is not stated. These are the 2024 rules. Does not invent a poster process. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/iswc/skills/* ~/.claude/skills/
cp -R packs/iswc/skills/* ~/.agents/skills/
cp -R packs/iswc/skills/* ~/.gemini/config/skills/
```
