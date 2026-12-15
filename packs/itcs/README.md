# ITCS skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ITCS

ITCS is Innovations in Theoretical Computer Science; the 2027 edition (the 18th) is at the Simons Institute, UC Berkeley, on 12 to 15 January 2027. It seeks research with innovative conceptual, technical or methodological agendas: a new concept, model or understanding, a new line of inquiry, new techniques or new applications of known ones, a bold even if preliminary vision, or surprising connections. Submissions are at least 11 point and single column with no other formatting rule and no stated page limit, with clear proofs of all central claims and a strongly recommended presentation of merits within the first 10 pages. Review is lightweight double-blind, a COI declaration is required, and posting to arXiv, ECCC or IACR is encouraged. Results at another archival conference are not considered, while a simultaneous journal submission is allowed. Accepted papers go to LIPIcs, with an option of a one-page abstract plus URL, at least one author presents in person, and a 20 to 25 minute pre-recorded talk is uploaded. The home page carries leftover text from earlier editions, which the pack ignores, and it describes no rebuttal, artifact evaluation, poster, camera-ready date or camera-ready page limit.

Call: https://itcs-conf.org/

Stored length: Single column, at least 11 point, no stated page limit; clear proofs of all central claims and merits within the first 10 pages. Lightweight double-blind, COI declaration, HotCRP. 2027 dates: abstract 2 September 2026 (04:59pm PDT), paper 4 September 2026 (04:59pm PDT), notification 6 November 2026, conference 12-15 January 2027. LIPIcs proceedings, optional one-page abstract plus URL. Read on 2026-12-15 from the 2027 home page.

| Skill | What it does |
|---|---|
| [itcs-topic-selection](skills/itcs-topic-selection/) | Use when deciding whether a theoretical computer science result fits ITCS, Innovations in Theoretical Computer Science, and how to frame its innovation: a new concept, model, technique, line of inquiry or surprising connection. Based on the 2027 page. Does not judge correctness. |
| [itcs-workflow](skills/itcs-workflow/) | Use when planning an ITCS submission cycle with the 2027 dates as a template: abstract 2 September 2026, paper 4 September, notification 6 November, conference 12-15 January 2027. Builds a backward plan. Does not state a camera-ready date, which the page does not give. |
| [itcs-writing-style](skills/itcs-writing-style/) | Use when writing or revising an ITCS paper: accessible to the whole theory community, clear proofs of all central claims, a concise statement of the merits within the first 10 pages, simple and straightforward prose, single column at 11 point. Based on the 2027 page. Does not write the proofs. |
| [itcs-related-work](skills/itcs-related-work/) | Use when positioning an ITCS paper: significance and place within or outside the field's literature, no omitted or anonymized key references, arXiv ECCC and IACR posting, and the rules on prior, simultaneous and subsequent submissions. Based on the 2027 page. Does not search the literature. |
| [itcs-experiments](skills/itcs-experiments/) | Use when an ITCS paper includes computational experiments or simulations alongside its theory. The 2027 page sets no experimental requirement at all, so this is advice on keeping them honest and subordinate to the proofs. Does not run experiments. |
| [itcs-reproducibility](skills/itcs-reproducibility/) | Use when making an ITCS paper verifiable: precise definitions, theorem statements with quantifiers, complete proofs of all central claims, the full version posted online before the conference, and any computation described. The page has no checklist. Does not check proofs. |
| [itcs-supplementary](skills/itcs-supplementary/) | Use when deciding where long proofs and extra material go for ITCS: inside the submission with clear proofs of all central claims, a full version posted online, and the one-page abstract option in the proceedings. The page describes no separate supplement. Does not state one. |
| [itcs-artifact](skills/itcs-artifact/) | Use when an ITCS paper has code or computed data and you ask whether an artifact track exists. The 2027 page describes none, so this covers posting code with the full version and the anonymity of links. Does not invent a badge. |
| [itcs-submission](skills/itcs-submission/) | Use when auditing the final ITCS PDF: at least 11 point, single column, no names, affiliations or emails, proofs of all central claims, a merits section in the first 10 pages, a COI declaration and any AI Disclosure at the end. Reports blockers. Does not edit the paper. |
| [itcs-review-process](skills/itcs-review-process/) | Use when anticipating ITCS reviews: lightweight double-blind, confidential submissions, PC-authored papers with no advantage, a premium on simple writing and the policies on parallel submission and AI use by authors. The page gives no review form or rebuttal. Does not predict scores. |
| [itcs-author-response](skills/itcs-author-response/) | Use when an ITCS decision arrives and you ask whether a rebuttal exists. The 2027 page describes none, so this covers reading the reviews, preparing the accepted-paper steps and what to do after a rejection. Does not invent a response form. |
| [itcs-camera-ready](skills/itcs-camera-ready/) | Use when preparing an accepted ITCS paper: the LIPIcs electronic proceedings, the one-page abstract option on request to the PC chair, the full version posted online before the conference, the AI Disclosure and an in-person presenter. The page gives no camera-ready date or page limit. Does not state them. |
| [itcs-oral](skills/itcs-oral/) | Use when preparing the ITCS talk: an in-person presentation by at least one registered author, a 20 to 25 minute pre-recorded talk uploaded for online posting, and the 2 to 3 minute Graduating bits session. The page gives no live-talk length. Does not state one. |
| [itcs-poster](skills/itcs-poster/) | Use when an ITCS programme asks for a poster. The 2027 page describes no poster session, so this gives a one-page layout for a theory result as advice and tells you to follow the organizers. Does not state a poster size, and does not treat Graduating bits as a poster. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/itcs/skills/* ~/.claude/skills/
cp -R packs/itcs/skills/* ~/.agents/skills/
cp -R packs/itcs/skills/* ~/.gemini/config/skills/
```
