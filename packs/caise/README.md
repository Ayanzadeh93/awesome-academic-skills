# CAiSE skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about CAiSE

CAiSE is the International Conference on Advanced Information Systems Engineering. The 2027 call (7 to 11 June 2027) asks for full papers with the theme Hybrid Intelligent Information Systems Engineering and requires papers on a subfield to position their results in the wider IS Engineering context. There are three types, technical, empirical and exploratory, at most 14 pages excluding references but including figures and appendices, in the new Springer LNCS template of 3 September 2026. Review is double-blind, with at least two PC reviews and a third from a program board member for positive papers. The abstract on 4 November 2026 is mandatory and firm. Submission requires an Artifact Availability and Reproducibility Statement and an AI usage statement. The call describes no author response, camera-ready page limit, artifact-evaluation track or talk length.

Call: https://caise2027seville.org/calls/papers/

Stored length: Technical, empirical or exploratory papers, at most 14 pages excluding references but including text, figures and appendices; new Springer LNCS template (3 September 2026); double-blind; EasyChair. Abstract 4 November 2026 (mandatory, firm), paper 15 November 2026 (firm), notification 10 February 2027, camera-ready 15 March 2027, registration 20 March 2027 (AoE). Read on 2026-12-14 from the 2027 call.

| Skill | What it does |
|---|---|
| [caise-topic-selection](skills/caise-topic-selection/) | Use when deciding whether a result fits CAiSE 2027 and which of its three paper types, technical, empirical or exploratory, to choose, with the Hybrid Intelligent Information Systems Engineering theme and the call's demand to position the work in the wider IS Engineering context. Does not judge whether the idea is good. |
| [caise-workflow](skills/caise-workflow/) | Use when planning the CAiSE 2027 cycle: the mandatory firm abstract on 4 November 2026, the firm paper deadline on 15 November, notification on 10 February 2027 and camera-ready on 15 March. Builds a backward plan. Does not extend any deadline. |
| [caise-writing-style](skills/caise-writing-style/) | Use when drafting a CAiSE 2027 paper: the three paper types, explicit problem, real-world impact and research method, positioning in the wider IS Engineering context, third-person self-citation, keywords and the AI usage statement. Does not rewrite prose for you. |
| [caise-related-work](skills/caise-related-work/) | Use when writing or auditing the related work of a CAiSE paper, positioning against the state of the art as the call requires, citing across IS Engineering subfields to avoid silos and treating the suggested Pastor et al. 2026 article. Does not claim a complete survey. |
| [caise-experiments](skills/caise-experiments/) | Use when designing or auditing the evaluation of a CAiSE paper by type: controlled lab evaluation for technology-oriented papers, real-world evaluation for method-oriented papers, argumentation for conceptual papers and sound method for empirical papers. Does not run studies. |
| [caise-reproducibility](skills/caise-reproducibility/) | Use when preparing the Artifact Availability and Reproducibility Statement that CAiSE 2027 requests at submission, with anonymised repositories and a plan for archiving. The reviewers take the statement into account. Does not promise a badge, since the call describes none. |
| [caise-supplementary](skills/caise-supplementary/) | Use when deciding what stays in the 14-page CAiSE paper and what moves to linked supplementary material, given that the limit includes figures and appendices and only references are excluded. Does not allow extra pages, since the call gives none. |
| [caise-artifact](skills/caise-artifact/) | Use when packaging code, data, models and study instruments for a CAiSE paper. The 2027 call has no artifact-evaluation committee or badges, but asks for an Artifact Availability and Reproducibility Statement and anonymised repositories. Does not claim a badge. |
| [caise-submission](skills/caise-submission/) | Use when auditing the final CAiSE 2027 PDF and EasyChair entry: the new LNCS template, 14 pages excluding references, double-blind text, the paper type, keywords, the artifact statement and the AI usage statement. Reports blockers. Does not edit the paper. |
| [caise-review-process](skills/caise-review-process/) | Use when you need to know how a CAiSE 2027 paper is reviewed: at least two PC reviews, a third by a program board member if positive, online discussion and a program board meeting, with double-blind review and the desk-rejection rules. States what the call does not say. Does not predict outcomes. |
| [caise-author-response](skills/caise-author-response/) | Use when a CAiSE 2027 decision arrives and you ask whether a rebuttal exists. The call describes no author response, so this covers reading the reviews, camera-ready planning and what changes are allowed after acceptance. Does not invent a response form. |
| [caise-camera-ready](skills/caise-camera-ready/) | Use when preparing the CAiSE 2027 camera-ready due 15 March 2027: Springer LNCS proceedings, identity restored, the AI usage statement, the archived artifact link and author registration by 20 March. Does not state a final page limit, which the call does not give. |
| [caise-oral](skills/caise-oral/) | Use when preparing a CAiSE 2027 talk: accepted papers are presented at the conference, the audience spans conceptual modelling, process, requirements, architecture and AI researchers, and the theme is hybrid intelligent IS engineering. Does not state a talk length, which the call does not give. |
| [caise-poster](skills/caise-poster/) | Use when making a poster for CAiSE 2027 or its forum or doctoral sessions. One claim, one architecture or model figure, the position in IS Engineering and a QR code to the archive. The main paper call describes no poster track, so follow the programme. Does not assume a board size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/caise/skills/* ~/.claude/skills/
cp -R packs/caise/skills/* ~/.agents/skills/
cp -R packs/caise/skills/* ~/.gemini/config/skills/
```
