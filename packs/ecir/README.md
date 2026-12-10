# ECIR skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about ECIR

ECIR is the European Conference on Information Retrieval, published in Springer LNCS. Its call is split into tracks with different rules: full papers (12 pages), short papers (6 pages), replicability, resource and IR-for-Good papers. Appendices count toward the page limit, references do not, and papers over the limit are desk rejected. Full, short, replicability and IR-for-Good submissions are double-blind, resource papers are single-blind, and the calls describe a two-stage review with a meta-reviewer but no author rebuttal. IR-for-Good requires a theory of change for new tools, methods and resources. Replicability accepts different-team reproductions, not repeats by the original authors. Accepted papers must be presented in person. The 2027 cycle (conference 21 to 25 March 2027, Southampton) had already closed on the read date, with notifications on 7 December 2026, so these are the last published rules and a later call may change them.

Call: https://www.ecir2027.co.uk/call-for-full-papers

Stored length: Full papers are up to 12 pages plus unlimited references, appendices count, double-blind, Springer LNCS. Abstract 21 September 2026, paper 5 October 2026 for the 2027 cycle, now closed. Read on 2026-12-09 from the 2027 call.

| Skill | What it does |
|---|---|
| [ecir-topic-selection](skills/ecir-topic-selection/) | Use when judging whether a paper belongs at ECIR and in which track: full, short, replicability, resource or IR-for-Good, or whether SIGIR, CIKM, RecSys, WSDM or a journal fits better. Tests fit against the 2027 calls. Does not draft the paper. |
| [ecir-workflow](skills/ecir-workflow/) | Use when scheduling an ECIR submission: abstract and paper deadlines per track, the two-stage review, notification, camera-ready, registration and in-person presentation. Assigns owners and dates from the 2027 cycle. Does not write sections. |
| [ecir-writing-style](skills/ecir-writing-style/) | Use when writing or tightening an ECIR paper in Springer LNCS style: 12 pages for full papers, 6 for short, with references unlimited and appendices counted, and an abstract that works in reviewer bidding. Does not check the template. |
| [ecir-related-work](skills/ecir-related-work/) | Use when positioning an ECIR paper against prior retrieval and recommendation work under double-blind review: preprints, technical reports, dual submission, workshop papers and anonymity. Does not run the literature search. |
| [ecir-experiments](skills/ecir-experiments/) | Use when planning or auditing experiments for an ECIR paper: test collections, baselines, tuning budgets, metrics and significance tests, user studies and the evaluation criteria the replicability and resource calls publish. Does not run anything. |
| [ecir-reproducibility](skills/ecir-reproducibility/) | Use when making an ECIR paper reproducible, or writing for the replicability track: anonymous code at review, permanent repositories, documented preparation, and the terms the ACM artifact badging guidelines define. Does not certify results. |
| [ecir-supplementary](skills/ecir-supplementary/) | Use when deciding what ECIR submissions may carry beyond the page limit: appendices that count, references that do not, anonymous artifact repositories and the absence of a separate supplementary file in the calls. Does not shorten the paper for you. |
| [ecir-artifact](skills/ecir-artifact/) | Use when releasing code, runs, models or data for an ECIR paper: anonymous at review for double-blind tracks, permanent repositories for resource papers, licences and maintenance plans. Does not claim an ECIR badge, which the calls do not describe. |
| [ecir-submission](skills/ecir-submission/) | Use when auditing the final ECIR PDF and EasyChair entry: Springer LNCS template, page limit per track including appendices, anonymisation for double-blind tracks, ORCIDs, track selection and authorship freeze. Reports blockers. Does not edit the paper. |
| [ecir-review-process](skills/ecir-review-process/) | Use when you want to know how ECIR judges papers: double-blind or single-blind by track, the two-stage review with a meta-reviewer, desk-rejection grounds, findings papers and the track-specific criteria. Explains from the 2027 calls. Does not forecast a decision. |
| [ecir-author-response](skills/ecir-author-response/) | Use when you receive ECIR reviews and want to know what to do: the 2027 calls describe no author response, so this explains what is stated, what to do with the reviews, and how to prepare camera-ready changes. Does not invent a rebuttal window. |
| [ecir-camera-ready](skills/ecir-camera-ready/) | Use when preparing an accepted ECIR paper for Springer LNCS: 13 pages plus references, appendices before references, ORCIDs, the signed License to Publish, registration and in-person presentation. Uses the 2027 dates as the template for the cycle. |
| [ecir-oral](skills/ecir-oral/) | Use when preparing an ECIR presentation: one claim for an IR audience, the evidence slide, likely questions on baselines and significance. Does not state a slot length or format, which the programme sets. |
| [ecir-poster](skills/ecir-poster/) | Use when designing a poster for an ECIR paper: one claim, one result and a spoken tour. Does not assume a board size, orientation or poster session, which the calls do not state. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/ecir/skills/* ~/.claude/skills/
cp -R packs/ecir/skills/* ~/.agents/skills/
cp -R packs/ecir/skills/* ~/.gemini/config/skills/
```
