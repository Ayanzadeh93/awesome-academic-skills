# ICDT skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ICDT

ICDT is the International Conference on Database Theory, held jointly with EDBT since 2009; the 30th edition is in Lille on 6 to 8 April 2027. It has two submission cycles, each with an abstract date a week before the paper date, and a rebuttal only in the second. Regular papers are anonymized, in LIPIcs style, 15 pages excluding references with a clearly marked appendix read at the committee's discretion; the short 'Database Theory in Action' track is 4 pages plus references and not anonymized. Conflicts must be declared by the abstract deadline, and undeclared or spurious ones lead to desk rejection. AI use relevant to the conclusions must be described. The call has no artifact, poster, talk-length or camera-ready date for ICDT, and the skills say so.

Call: https://edbticdt2027.github.io/contents/ICDT_CFP.html

Stored length: Two cycles for 2027 (both closed): abstract 3 March and 3 September 2026, paper 10 March and 10 September, rebuttal 3 to 7 November (cycle 2 only), notification 1 June and 1 December (AoE). Regular papers 15 pages excluding references, anonymized, LIPIcs; Database Theory in Action 4 pages plus references. CMT submission; LIPIcs proceedings. Read on 2026-12-15 from the ICDT 2027 call and the EDBT/ICDT dates page.

| Skill | What it does |
|---|---|
| [icdt-topic-selection](skills/icdt-topic-selection/) | Use when deciding whether work fits ICDT and which track to send it to: Regular Research Papers or Database Theory in Action. Reports fit, foundational emphasis and the desk-rejection risk. Does not judge quality. |
| [icdt-workflow](skills/icdt-workflow/) | Use when planning an ICDT submission backward from the call: two cycles, each with an abstract date a week before the paper date, a rebuttal only in the second cycle, and a rule against moving a rejected paper to the next cycle. Does not set this year's dates. |
| [icdt-writing-style](skills/icdt-writing-style/) | Use when drafting an ICDT paper: LIPIcs style in English, 15 pages excluding references with a clearly marked appendix read at the committee's discretion, and a Database Theory in Action title prefix. The call gives no further style rules. Does not write the text. |
| [icdt-related-work](skills/icdt-related-work/) | Use when positioning an ICDT paper: results must be unpublished and not under submission elsewhere, own prior work is cited like anyone else's, anonymized citations are allowed for privileged systems, and preprints are allowed but not labelled. Does not choose citations. |
| [icdt-experiments](skills/icdt-experiments/) | Use when presenting ICDT results: precise theorems, proof sketches in the body and full proofs in the marked appendix, plus the AI disclosure rule for proofs, code, datasets and figures. The call mentions no experiments. Lists what to state. Does not prove anything. |
| [icdt-reproducibility](skills/icdt-reproducibility/) | Use when preparing an ICDT paper for checking: the call has no reproducibility or artifact policy, makes authors accountable for the manuscript, requires AI disclosure for artifacts behind the conclusions, and asks DTiA papers for pointers to tools and repositories. Does not host files. |
| [icdt-supplementary](skills/icdt-supplementary/) | Use when deciding what goes beyond the ICDT page limit: one clearly marked appendix read at the committee's discretion, no online appendices, and no other supplement channel in the call. Says where each kind of content goes. Does not trim the paper. |
| [icdt-artifact](skills/icdt-artifact/) | Use when asked about ICDT artifact evaluation: the call describes none and asks only that Database Theory in Action papers point to tools and repositories. Says what is and is not stated. Does not invent an artifact process. |
| [icdt-submission](skills/icdt-submission/) | Use when auditing the final ICDT PDF: LIPIcs style, 15 pages excluding references for regular papers, no authors or acknowledgments, conflicts declared by the abstract date, and CMT upload. Reports blockers before desk rejection. Does not edit. |
| [icdt-review-process](skills/icdt-review-process/) | Use when anticipating ICDT reviews: anonymous review for regular papers with a program committee and senior members, desk rejection for scope, integrity or conflict violations, a rebuttal only in cycle 2, and best-paper and newcomer awards. Does not predict scores. |
| [icdt-author-response](skills/icdt-author-response/) | Use when answering ICDT reviews: a rebuttal window of 3 to 7 November in the second 2027 cycle, none listed for the first, and no length or content rule in the call. Does not write the response. |
| [icdt-camera-ready](skills/icdt-camera-ready/) | Use when preparing an accepted ICDT paper: LIPIcs proceedings, authors keep their rights, at least one author registers and presents, and the ICDT lines of the call carry no camera-ready date. Reports blockers. Does not edit. |
| [icdt-oral](skills/icdt-oral/) | Use when preparing an ICDT talk: the call requires at least one author to register and present, asks authors who cannot travel to contact the chair early, and states no talk length or format. Says what is and is not stated. Does not set the slot. |
| [icdt-poster](skills/icdt-poster/) | Use when asked about posters at ICDT: the call describes no poster track or session, and Database Theory in Action is a paper track with a published four-page paper. Says what is and is not stated. Does not invent a poster process. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/icdt/skills/* ~/.claude/skills/
cp -R packs/icdt/skills/* ~/.agents/skills/
cp -R packs/icdt/skills/* ~/.gemini/config/skills/
```
