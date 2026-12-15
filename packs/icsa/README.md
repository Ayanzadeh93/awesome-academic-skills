# ICSA skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ICSA

ICSA is the IEEE International Conference on Software Architecture, held in Sydney in 2027 with the theme The Enduring Role of Software Architecture in an Evolving Landscape. Technical papers are at most 10 pages of main text including figures, tables and appendices plus 2 pages of references, in IEEE format, and are double-anonymous, with non-compliant papers desk-rejected. Criteria are novelty, relevance, rigor and soundness, verifiability and transparency, and presentation quality. No author response is described. At submission authors provide an anonymised artifact draft or explain why not, and accepted papers are expected to come with an artifact for the single-anonymous Artifacts Evaluation track (badges ROR, ORO, ROR-R, RER). The conference page said dates to be announced, and the call states no final page limit or presentation format.

Call: https://conf.researchr.org/track/icsa-2027/icsa-2027-papers

Stored length: Technical papers: 10 pages including appendices plus 2 for references, IEEE, double-anonymous, EasyChair. Abstract 30 October 2026, paper updates to 4 November 2026, notification 15 December 2026, camera-ready 11 January 2027. Read on 2026-12-10 from the 2027 call.

| Skill | What it does |
|---|---|
| [icsa-topic-selection](skills/icsa-topic-selection/) | Use when judging whether a paper belongs at ICSA, the IEEE International Conference on Software Architecture, against the 2027 theme and the technical papers track, and whether ICSE, FSE, ECSA or a journal fits better. Does not draft the paper. |
| [icsa-workflow](skills/icsa-workflow/) | Use when scheduling an ICSA 2027 submission: the 30 October abstract, the 4 November paper deadline, 15 December notification, 11 January camera-ready, and the artifact track that follows. Assigns owners and dates. Does not write sections. |
| [icsa-writing-style](skills/icsa-writing-style/) | Use when writing or tightening an ICSA paper in 10 pages of IEEE format with 2 extra for references: a clear architectural claim, double-anonymous prose, IEEE guidelines for AI-generated text and the open-science statement. Does not check the template. |
| [icsa-related-work](skills/icsa-related-work/) | Use when positioning an ICSA paper against software architecture literature under double-anonymous review: self-citation, concurrent and prior publication, the anti-plagiarism tool and what to compare against. Does not run the search. |
| [icsa-experiments](skills/icsa-experiments/) | Use when planning or auditing the evidence in an ICSA paper: case studies, surveys and interviews, mining studies, controlled experiments or tool evaluations of an architecture technique, plus threats to validity and verifiability. Does not run anything. |
| [icsa-reproducibility](skills/icsa-reproducibility/) | Use when making an ICSA paper verifiable: the open-science expectation, the anonymised artifact draft at submission, the later artifact submission, and what to record for studies with people or models. Does not certify results or award badges. |
| [icsa-supplementary](skills/icsa-supplementary/) | Use when deciding what material goes beyond an ICSA paper: appendices that count toward the 10 pages, an anonymised artifact draft, and what the call does not state about a separate supplementary file. Does not shorten the paper for you. |
| [icsa-artifact](skills/icsa-artifact/) | Use when preparing an artifact for the ICSA 2027 Artifacts Evaluation track: ROR, ORO, ROR-R and RER badges, single-anonymous review, registration at the NFDI4CS site, a 72-hour clarification window and archive choices. Does not promise a badge. |
| [icsa-submission](skills/icsa-submission/) | Use when auditing the final ICSA PDF and EasyChair entry: IEEE format, 10 pages including appendices plus 2 for references, double-anonymous text, AI-text guidelines, the anonymised artifact draft and the frozen author list. Reports blockers. Does not edit the paper. |
| [icsa-review-process](skills/icsa-review-process/) | Use when you want to know how ICSA 2027 judges papers: double-anonymous review for technical papers, the criteria, discussion leaders, the AI system that flags review-guideline breaches and desk rejection. Explains from the call. Does not forecast a decision. |
| [icsa-author-response](skills/icsa-author-response/) | Use when an ICSA decision arrives and you ask whether a rebuttal exists. The 2027 call describes no author response; this covers what to do instead: read the reviews, plan the camera-ready or the invited short paper, and contact the chairs only through the allowed channel. Does not invent a response form. |
| [icsa-camera-ready](skills/icsa-camera-ready/) | Use when preparing an accepted ICSA paper: the 11 January 2027 camera-ready date, IEEE Xplore publication, restoring names, registration and in-person presentation. Does not state a final page limit or copyright form, which the call does not give. |
| [icsa-oral](skills/icsa-oral/) | Use when preparing an ICSA research talk: one architectural claim for an audience of researchers and practitioners, the evidence slide, a diagram of the architecture and likely questions about subjects and generality. Does not state a slot length, which the programme sets. |
| [icsa-poster](skills/icsa-poster/) | Use when designing a poster for ICSA, whether for the poster option the 2027 call offers to rejected papers with potential or for another track. One claim, one architecture figure and a spoken tour. Does not assume a board size, which the call does not state. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/icsa/skills/* ~/.claude/skills/
cp -R packs/icsa/skills/* ~/.agents/skills/
cp -R packs/icsa/skills/* ~/.gemini/config/skills/
```
