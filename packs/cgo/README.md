# CGO skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about CGO

CGO is the IEEE/ACM International Symposium on Code Generation and Optimization, held in Salt Lake City on 20 to 24 March 2027 and co-located with HPCA, PPoPP and CC. It runs two submission rounds per year, in which a first-round paper can be accepted, conditionally accepted, rejected or invited to revise for the second round. Papers are at most 11 pages excluding the bibliography in ACM SIGPLAN format, double-blind, in HotCRP, and every author needs an ORCID. There are three types: standard, tool (title prefix Tool:, mandatory artifact evaluation) and practical experience (title prefix Practical:). Appendices go to anonymised supplementary material that reviewers need not read. Artifact evaluation is single-blind with a two-page Artifact Appendix before the references. ACM no longer requires AI-use disclosure but holds authors responsible for fabricated content. The pages read give no camera-ready date, page limit or talk length.

Call: https://2027.cgo.org/track/cgo-2027-papers

Stored length: Standard, tool and practical experience papers, at most 11 pages excluding bibliography, ACM SIGPLAN (acmart sigplan,screen,review,anonymous), double-blind, HotCRP. Round 1: paper 11 June 2026, rebuttal 21-23 July, notification 3 August. Round 2: paper 10 September 2026, rebuttal 27-29 October, notification 9 November. Artifact appendix up to 2 pages before the references. Read on 2026-12-14 from the 2027 call.

| Skill | What it does |
|---|---|
| [cgo-topic-selection](skills/cgo-topic-selection/) | Use when deciding whether a result fits CGO 2027 and which of its three paper types, standard research, tool or practical experience, to submit, with the title prefixes and the artifact obligation of each. Does not judge whether the idea is good. |
| [cgo-workflow](skills/cgo-workflow/) | Use when planning the CGO 2027 cycle across its two rounds, the possible outcomes of round one including an invitation to revise, and the artifact-evaluation dates. Builds a plan for each round. Does not state a camera-ready date, which the pages read do not give. |
| [cgo-writing-style](skills/cgo-writing-style/) | Use when drafting a CGO paper: the 11-page limit, a self-contained body, third-person self-citation, black-and-white readable plots, line numbers and the call's statement that authors are responsible for all text, figures, data and references. Does not rewrite prose for you. |
| [cgo-related-work](skills/cgo-related-work/) | Use when writing or auditing the related work of a CGO paper, comparing with existing compilers, tools and published techniques, treating tool papers' novelty-or-better-solution test and citing your own work without revealing identity. Does not claim a complete survey. |
| [cgo-experiments](skills/cgo-experiments/) | Use when designing or auditing the evaluation of a CGO paper: benchmarks, baselines with flags, hardware, repeated measurements, compile-time cost, and the tool-paper requirements for a benchmark repository and functional artifact. Does not run experiments. |
| [cgo-reproducibility](skills/cgo-reproducibility/) | Use when making a CGO result reproducible: the benchmark repository for tool papers, pinned toolchains, a container for the artifact, the Artifact Appendix of up to two pages and archival deposit for the Artifacts Available badge. Does not promise a badge. |
| [cgo-supplementary](skills/cgo-supplementary/) | Use when deciding what goes in the 11-page CGO paper and what goes in anonymised supplementary material uploaded at submission. The call says reviewers are not required to read either. Notes an inconsistency in how the call describes appendices. Does not allow content outside the supplementary file. |
| [cgo-artifact](skills/cgo-artifact/) | Use when preparing a CGO 2027 artifact: the mandatory route for tool papers, the optional route for accepted papers, the two-page Artifact Appendix before the references, single-blind review, containers, badges and the clarification and author-response periods. Does not promise a badge. |
| [cgo-submission](skills/cgo-submission/) | Use when auditing the final CGO PDF and HotCRP entry: ACM SIGPLAN review and anonymous options, 11 pages excluding bibliography, line and page numbers, letter size, black-and-white readability, the Tool or Practical title prefix, ORCIDs and declared conflicts. Reports blockers. Does not edit the paper. |
| [cgo-review-process](skills/cgo-review-process/) | Use when you need to know how a CGO paper is reviewed: two rounds, double-blind review, program committee plus outside referees, conditional acceptance, invited revisions and distinguished paper awards. States what the call does not say. Does not predict outcomes. |
| [cgo-author-response](skills/cgo-author-response/) | Use when writing a CGO author rebuttal in R1 or R2, answering an invitation to revise, or handling the artifact clarification and response periods. Triage reviews, answer with evidence from the submission and avoid unallowed promises. Does not state a rebuttal length, which the call does not give. |
| [cgo-camera-ready](skills/cgo-camera-ready/) | Use when preparing the CGO 2027 camera-ready: ACM Open Access and APC rules, ORCIDs, the official publication date and patents, artifact appendix and badges, and removing the Tool or Practical prefix. Does not state a camera-ready date or page limit, which the pages read do not give. |
| [cgo-oral](skills/cgo-oral/) | Use when preparing a CGO 2027 talk: in-person presentation is encouraged and remote presentation is allowed for authors who cannot travel for reasons beyond their control, in a joint HPCA, PPoPP, CC and CGO audience. Does not state a talk length, which the pages read do not give. |
| [cgo-poster](skills/cgo-poster/) | Use when designing a poster for CGO 2027, whose site lists a Student Research Competition and workshops, for a code generation or optimization result. One claim, a code or IR picture and a spoken tour. The papers call describes no poster track. Does not assume a board size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/cgo/skills/* ~/.claude/skills/
cp -R packs/cgo/skills/* ~/.agents/skills/
cp -R packs/cgo/skills/* ~/.gemini/config/skills/
```
