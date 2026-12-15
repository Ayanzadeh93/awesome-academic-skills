# DISC skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about DISC

DISC is the International Symposium on Distributed Computing, held in cooperation with EATCS. The 2026 symposium (the 40th) was in Rome on 9 to 13 November 2026. Submissions are anonymous PDFs in LIPIcs (lipics-v2021 with the anonymous option) through HotCRP, with a relaxed double-blind review. Regular papers have no page limit, but the first 15 pages excluding the title page and table of contents must carry the merits, and the submission must hold full proofs; brief announcements use 5 pages and a title starting 'Brief Announcement: '. A rebuttal phase runs 21 to 25 July. The final LIPIcs version is 15 pages excluding references (5 pages for a brief announcement), and one author presents in person with full registration. The call describes no artifact evaluation, no poster, no talk length, no rebuttal format and no review form.

Call: https://www.disc-conference.org/wp/disc2026/call-for-papers/

Stored length: Anonymous LIPIcs PDF on HotCRP, relaxed double-blind. Regular papers: no page limit, merits within the first 15 pages excluding title page and table of contents, full proofs included. Brief announcements: 5 pages, title starts 'Brief Announcement: '. 2026 dates (AoE): registration 27 May, submission 1 June, rebuttal 21-25 July, notification 5 August, camera-ready 19 August. Final version 15 pages excluding references. Read on 2026-12-15 from the 2026 call.

| Skill | What it does |
|---|---|
| [disc-topic-selection](skills/disc-topic-selection/) | Use when deciding whether a result fits DISC, the International Symposium on Distributed Computing, and whether it should go in as a regular paper or a brief announcement. Based on the 2026 call. Does not judge whether the result is correct or new. |
| [disc-workflow](skills/disc-workflow/) | Use when planning a DISC submission cycle with the 2026 dates as a template: registration 27 May, submission 1 June, rebuttal 21-25 July, notification 5 August, camera-ready 19 August. Builds a backward plan. Does not state next edition's dates. |
| [disc-writing-style](skills/disc-writing-style/) | Use when drafting or revising a DISC paper so the first 15 pages carry the contribution, the claims are stated precisely, self-references stay in the third person and the text serves both a broad audience and experts. Based on the 2026 call. Does not write the proofs. |
| [disc-related-work](skills/disc-related-work/) | Use when writing the related-work discussion of a DISC paper: positioning against prior bounds and protocols, third-person self-citation, no anonymized key references, verified references and a brief announcement that points to its full version. Based on the 2026 call. Does not search the literature. |
| [disc-experiments](skills/disc-experiments/) | Use when a DISC paper includes experimental evaluation of a distributed algorithm or system, a topic the 2026 call lists: environment, workload, faults, baselines, repetitions and honest claims. The call sets no protocol, so this is advice. Does not run the experiments. |
| [disc-reproducibility](skills/disc-reproducibility/) | Use when making a DISC paper verifiable: full proofs of all claims in the submission, an explicit model, pseudocode that matches the proofs, and any experiment described fully. The 2026 call has no reproducibility checklist. Does not run a checker. |
| [disc-supplementary](skills/disc-supplementary/) | Use when deciding where long proofs, extra experiments and the full version go for DISC: one submission with no page limit, the 15-page window, no separate supplement described, and the final 15-page proceedings limit. Based on the 2026 call. Does not state a supplement upload. |
| [disc-artifact](skills/disc-artifact/) | Use when a DISC submission has software or data and you ask whether an artifact track exists. The 2026 call describes none, so this covers publishing code safely, the brief announcement for a software distribution and anonymity. Does not invent an evaluation badge. |
| [disc-submission](skills/disc-submission/) | Use when auditing the final DISC PDF: lipics-v2021 with the anonymous option, no names, affiliations or emails, the 15-page window or 5 pages for a brief announcement, conflicts declared and any AI disclosure. Reports blockers. Does not edit the paper. |
| [disc-review-process](skills/disc-review-process/) | Use when anticipating DISC reviews: relaxed double-blind, conflict-of-interest definition, reviewer confidentiality and the ban on uploading submissions to LLMs, the authors-as-reviewers expectation and final decisions. The call states no review form. Does not predict scores. |
| [disc-author-response](skills/disc-author-response/) | Use when the DISC rebuttal phase opens, 21-25 July in the 2026 cycle, and you draft the response to reviewers. The call names the phase and its dates but gives no length or format, so this is advice. Does not invent a word limit or promise a decision change. |
| [disc-camera-ready](skills/disc-camera-ready/) | Use when preparing the DISC camera-ready due 19 August in the 2026 cycle: LIPIcs guidelines, 15 pages excluding references or 5 pages for a brief announcement, authors restored, AI disclosure, a full version on arXiv and one presenter with full registration. Does not edit the paper. |
| [disc-oral](skills/disc-oral/) | Use when preparing the DISC talk: an in-person presentation by one author with full registration, according to the final schedule. The 2026 call gives no talk length, so the structure here is advice. Does not state a duration. |
| [disc-poster](skills/disc-poster/) | Use when a DISC programme asks for a poster. The 2026 call describes no poster session or poster track, so this gives a one-page layout for a distributed-computing result as advice and tells you to follow the organizers. Does not state a poster size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/disc/skills/* ~/.claude/skills/
cp -R packs/disc/skills/* ~/.agents/skills/
cp -R packs/disc/skills/* ~/.gemini/config/skills/
```
