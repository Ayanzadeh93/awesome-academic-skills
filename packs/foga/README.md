# FOGA skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about FOGA

FOGA is the ACM/SIGEVO Conference on Foundations of Genetic Algorithms, a single-track event whose proceedings are published by ACM. The pages these skills follow are the 2025 edition (FOGA XVIII, Leiden, 27 to 29 August 2025); the later edition's site was not read. Papers range from rigorous mathematical results to careful empirical studies on evolutionary algorithms and randomized search heuristics. A submission is a PDF in the ACM two-column sigconf style of at most 12 pages including references, reviewed double-blind on originality, correctness, clarity, significance and presentation, with no rebuttal and no appeal. Submission is through Linklings with a separate account from GECCO. Camera-ready needs the ACM copyright process with DOI and ISBN lines, embedded Type 1 or TrueType fonts with no Type 3, mandatory CCS concepts and keywords on page 1, and ORCID IDs. The pages describe no artifact evaluation, talk length or poster track.

Call: https://naco.liacs.nl/foga2025/submission

Stored length: At most 12 pages including references; ACM sigconf two-column; double-blind; no rebuttal, decisions final. 2025 dates (AoE): submission 2 May extended to 5 May, notification 27 June, camera-ready 10 July, early registration 20 July, conference 27 to 29 August 2025 in Leiden. Read on 2026-12-15 from the 2025 conference site.

| Skill | What it does |
|---|---|
| [foga-topic-selection](skills/foga-topic-selection/) | Use when deciding whether work fits FOGA: the foundations of evolutionary algorithms and randomized search heuristics, from rigorous mathematical results to careful empirical studies, with the listed topics and the invitation to extend a recent short paper. Reports fit. Does not rank ideas. |
| [foga-workflow](skills/foga-workflow/) | Use when planning a FOGA submission backward from the call: one May deadline, notification in late June, camera-ready in mid July and an ACM copyright process with ORCID IDs. Does not set this year's dates. |
| [foga-writing-style](skills/foga-writing-style/) | Use when drafting a FOGA paper: the selection criteria of originality, correctness, clarity, significance and quality of presentation, double-blind neutrality when citing prior work, and mandatory CCS concepts and keywords. Does not write the text. |
| [foga-related-work](skills/foga-related-work/) | Use when positioning a FOGA paper: stating how it advances the understanding of search heuristics against prior theory and empirical studies, citing your own work neutrally for double-blind review, and describing an extension of a recent short paper. Does not choose citations. |
| [foga-experiments](skills/foga-experiments/) | Use when reporting FOGA empirical work: the call welcomes carefully crafted empirical studies and lists benchmarking topics including performance measures, benchmark selection and statistical aspects, but sets no experimental rule. Lists what to report. Does not run experiments. |
| [foga-reproducibility](skills/foga-reproducibility/) | Use when making a FOGA paper's results repeatable: the call welcomes supplementary material that is not essential and describes no artifact or code policy. Lists what to record. Does not host files. |
| [foga-supplementary](skills/foga-supplementary/) | Use when deciding what goes in FOGA supplementary material: welcomed but never essential, the 12-page limit including references and the rule that over-length papers are rejected without review. Does not trim the paper. |
| [foga-artifact](skills/foga-artifact/) | Use when asked about artifacts at FOGA: the 2025 pages describe no artifact evaluation, badges or code policy. Says what is and is not stated and what to prepare anyway. Does not invent an artifact process. |
| [foga-submission](skills/foga-submission/) | Use when auditing the final FOGA PDF: ACM sigconf two-column format, 12 pages including references, no names or affiliations, neutral prior-work citations and the separate Linklings account. Reports blockers. Does not edit. |
| [foga-review-process](skills/foga-review-process/) | Use when anticipating FOGA reviews: double-blind review judged on originality, correctness, clarity, significance and presentation, no rebuttal and final decisions that cannot be appealed. Does not predict outcomes. |
| [foga-author-response](skills/foga-author-response/) | Use when asked about an author response at FOGA: the call states there is no rebuttal and that decisions are final and cannot be appealed. Says so and gives a plan for using the reviews. Does not invent a response channel. |
| [foga-camera-ready](skills/foga-camera-ready/) | Use when preparing an accepted FOGA paper: ACM sigconf template with the DOI, ISBN and conference lines from the copyright process, embedded Type 1 or TrueType fonts with no Type 3 (including matplotlib settings), mandatory CCS concepts and keywords, ORCID IDs. Reports blockers. Does not edit. |
| [foga-oral](skills/foga-oral/) | Use when preparing a FOGA talk: the pages describe a single-track workshop with a full program but give no talk length or slide rules. Says what is and is not stated and gives a plan. Does not set the slot. |
| [foga-poster](skills/foga-poster/) | Use when asked about a poster at FOGA: the 2025 pages describe no poster track or format. Says what is and is not stated and what to do for a short or related result. Does not invent a poster process. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/foga/skills/* ~/.claude/skills/
cp -R packs/foga/skills/* ~/.agents/skills/
cp -R packs/foga/skills/* ~/.gemini/config/skills/
```
