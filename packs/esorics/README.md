# ESORICS skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ESORICS

ESORICS is the European Symposium on Research in Computer Security; the 31st edition is in Rome on 14 to 18 September 2026. The EasyChair call states one deadline of 21 April 2026 for abstract and paper, with updating allowed until then. Submissions are explicitly not required to be anonymous. A single English PDF is 16 pages at 10 point and 20 pages at most including references and appendices, in the Springer LNCS template, and the paper must be intelligible without appendices because committee members need not read them. Conflicts are declared at submission, one author may submit up to six papers, and proceedings appear in Springer LNCS. The call text has no rebuttal, notification or camera-ready date, artifact, talk, poster or reproducibility rule, and the conference site (a Google Sites page) could not be read, so the skills say so.

Call: https://easychair.org/cfp/ESORICS-2026

Stored length: 21 April 2026 abstract and paper (one deadline); Rome, 14 to 18 September 2026. English single PDF, 16 pages at 10 point and 20 pages at most including references and appendices; Springer LNCS template; anonymity not required; conflicts declared at submission; at most six papers per author; Springer LNCS proceedings. Read on 2026-12-15 from the EasyChair call.

| Skill | What it does |
|---|---|
| [esorics-topic-selection](skills/esorics-topic-selection/) | Use when deciding whether work fits ESORICS: computer security and privacy across access control, privacy technologies, systems, network, software and hardware security, formal methods, usable security and AI security. Reports fit against the call's topic list. Does not rank ideas. |
| [esorics-workflow](skills/esorics-workflow/) | Use when planning an ESORICS submission backward from the call: one listed deadline for both abstract and paper, updating allowed until it, and no notification, rebuttal or camera-ready date in the call text. Does not set this year's dates. |
| [esorics-writing-style](skills/esorics-writing-style/) | Use when drafting an ESORICS paper: English, Springer LNCS template (LaTeX or Word), 16 pages at 10 point and 20 pages at most with references and appendices, readable without appendices. The call gives no further style rule. Does not write the text. |
| [esorics-related-work](skills/esorics-related-work/) | Use when positioning an ESORICS paper: originality, no substantial overlap with published or simultaneously submitted work to a journal or a conference or workshop with proceedings, and a cap of six papers per author. The call has no anonymity rule. Does not choose citations. |
| [esorics-experiments](skills/esorics-experiments/) | Use when designing the security evidence for an ESORICS paper: the call states no evaluation rules, so this lists what to report, namely threat model, attack or proof setup, baselines, cost and limits. Lists what to report. Does not run experiments. |
| [esorics-reproducibility](skills/esorics-reproducibility/) | Use when preparing ESORICS results for others to check: the call states no reproducibility, artifact or disclosure policy, so this lists what to release and what to ask the chairs, including responsible disclosure for attacks. Does not host files. |
| [esorics-supplementary](skills/esorics-supplementary/) | Use when deciding what goes beyond the ESORICS main text: appendices count toward the 20-page total and need not be read by the committee, and the call mentions no separate supplementary file. Says where each kind of content goes. Does not trim the paper. |
| [esorics-artifact](skills/esorics-artifact/) | Use when asked about ESORICS artifact evaluation: the call text describes none. Says what is and is not stated and what to ask the chairs. Does not invent an artifact process. |
| [esorics-submission](skills/esorics-submission/) | Use when auditing the final ESORICS PDF: single English PDF, 16 pages at 10 point and 20 at most with references and appendices, Springer LNCS template, anonymity optional, conflicts declared at submission, at most six papers per author. Reports blockers. Does not edit. |
| [esorics-review-process](skills/esorics-review-process/) | Use when anticipating ESORICS reviews: a technical program committee that need not read appendices, conflicts declared at submission, and no review model, rebuttal or score scale in the call text. Says what is and is not stated. Does not predict scores. |
| [esorics-author-response](skills/esorics-author-response/) | Use when answering ESORICS reviews: the call text states no rebuttal, response window, length or format. Says what is and is not stated and how to proceed. Does not write the response. |
| [esorics-camera-ready](skills/esorics-camera-ready/) | Use when preparing an accepted ESORICS paper: Springer LNCS proceedings, and no camera-ready date, page extension, copyright or registration rule in the call text. Reports blockers. Does not edit. |
| [esorics-oral](skills/esorics-oral/) | Use when preparing an ESORICS talk: the call text states no talk length, format or presenter rule, and mentions a technical program with invited talks and collocated workshops. Says what is and is not stated. Does not set the slot. |
| [esorics-poster](skills/esorics-poster/) | Use when asked about posters at ESORICS: the call text describes no poster session, poster abstract or deadline. Says what is and is not stated. Does not invent a poster process. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/esorics/skills/* ~/.claude/skills/
cp -R packs/esorics/skills/* ~/.agents/skills/
cp -R packs/esorics/skills/* ~/.gemini/config/skills/
```
