# DSN skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about DSN

DSN is the IEEE International Conference on Dependable Systems and Networks; the 2027 edition (the 57th) is in Berlin on 22 to 25 June 2027. It fuses dependability and security, and authors pick one of three research-track categories: regular papers of 11 pages, practical experience reports of 7 and tool descriptions of 7, with references excluded and appendices counted. The format is the IEEE two-column 10-point template as a single PDF with embedded fonts. Review is double-blind with outside referees and an early-rejection round. Papers that survive may submit a revised paper with one extra page and at most 30 percent new content, together with a rebuttal strictly limited to 750 words, and every accepted paper gets a shepherd. A separate artifact track for accepted papers awards Available, Reviewed and Reproducible badges for artifacts archived on Zenodo or Figshare, with a Distinguished Artifact Award. The call requires an AI Tool Usage section for generated content, an ethics discussion where relevant, and at least one author registered and presenting in person. The call states no talk length and describes no poster session. Industry Track (6 pages, single-blind) and Disrupt (4 pages plus references) have their own calls.

Call: https://dsn2027-berlin.github.io/call-for-contributions/

Stored length: Regular 11 pages, experience report 7, tool 7, references excluded and appendices counted; revised and final versions get one extra page (12 and 8). IEEE two-column 10-point, abstract at most 150 words, double-blind. 2027 dates (AoE): abstract 25 November 2026, paper 2 December 2026, early reject 26 January 2027, rebuttal and revision 12 to 26 February, notification 18 March, artifacts 25 March, camera-ready 24 April 2027, conference 22 to 25 June 2027. Read on 2026-12-15 from the 2027 call.

| Skill | What it does |
|---|---|
| [dsn-topic-selection](skills/dsn-topic-selection/) | Use when deciding whether work fits the DSN research track, the IEEE conference on Dependable Systems and Networks, and which paper category to submit: regular, practical experience report or tool description. Based on the 2027 call. Does not judge correctness. |
| [dsn-workflow](skills/dsn-workflow/) | Use when planning a DSN research-track submission against the 2027 schedule: abstract, paper, early rejection, a rebuttal and revision window, notification, optional artifact, and camera-ready. Plans backwards from the dates. Does not write the paper. |
| [dsn-writing-style](skills/dsn-writing-style/) | Use when writing or revising a DSN paper: a first page that carries the title, paper type and a 150-word abstract, a clear novel contribution, practical applicability and validity, and the criteria the committee uses. Does not rewrite the paper. |
| [dsn-related-work](skills/dsn-related-work/) | Use when writing related work for a DSN submission under double-blind rules: citing your own work in the third person without omitting it, how to cite a concurrent submission, anonymous references, and arXiv postings with a different title. Does not search the literature. |
| [dsn-experiments](skills/dsn-experiments/) | Use when designing or reporting DSN experiments: fault injection, attack evaluation, dependability measurement or field-data analysis, with enough detail for reproducibility as the call requires, an ethics statement where needed, and AI-use disclosure for generated data. Does not run experiments. |
| [dsn-reproducibility](skills/dsn-reproducibility/) | Use when making a DSN paper reproducible: the call's expectation of enough detail in every paper, the open-science policy, the declaration of artifact intent at submission, and what to archive on Zenodo or Figshare. Does not run the artifact. |
| [dsn-supplementary](skills/dsn-supplementary/) | Use when deciding where extra material goes for a DSN paper: the page limit includes appendices, only references are excluded, the rebuttal accepts no images or links, and artifacts come after acceptance. Does not trim the paper. |
| [dsn-artifact](skills/dsn-artifact/) | Use when preparing a DSN artifact for accepted papers: IEEE Xplore badges Available, Reviewed and Reproducible, Zenodo or Figshare archiving, single-blind evaluation, kick-the-tires, the Distinguished Artifact Award and the 2027 dates. Does not run the artifact. |
| [dsn-submission](skills/dsn-submission/) | Use when auditing the final DSN PDF: IEEE two-column 10-point format, page limit by category with references excluded, a first page with title, paper type and a 150-word abstract, embedded fonts, anonymity and file size. Reports blockers. Does not edit the paper. |
| [dsn-review-process](skills/dsn-review-process/) | Use when anticipating DSN reviews: double-blind review with outside referees, early rejection, the rebuttal and revision rounds, shepherding, the withdrawal rule, confidentiality, the conflict policy and the best paper process. The call gives no review form. Does not predict scores. |
| [dsn-author-response](skills/dsn-author-response/) | Use when answering DSN reviews: a rebuttal strictly limited to 750 words, text only, plus a revised paper with one extra page, no more than 30 percent new content, and changes marked and described. Dates for 2027 included. Does not decide the outcome. |
| [dsn-camera-ready](skills/dsn-camera-ready/) | Use when preparing an accepted DSN paper: the shepherd's approval, the 12 or 8 page final limit, the AI Tool Usage section, IEEE publication, the 24 April 2027 deadline and the in-person presenter. The call gives no detailed camera-ready procedure. Does not state one. |
| [dsn-oral](skills/dsn-oral/) | Use when preparing a DSN talk: the in-person presentation expectation, dedicated sessions for Industry Track papers, the Best Paper Session and the audience vote for the Distinguished Best Paper Award. The call states no talk length. Does not set the slot. |
| [dsn-poster](skills/dsn-poster/) | Use when asked about posters at DSN: the 2027 call for contributions and the important-dates page describe no poster session, only the research, Industry, Disrupt, artifact and workshop tracks. This skill says what is not stated and where to ask. Does not invent a poster track. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/dsn/skills/* ~/.claude/skills/
cp -R packs/dsn/skills/* ~/.agents/skills/
cp -R packs/dsn/skills/* ~/.gemini/config/skills/
```
