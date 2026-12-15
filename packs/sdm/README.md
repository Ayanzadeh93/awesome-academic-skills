# SDM skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about SDM

SDM is the SIAM International Conference on Data Mining; SDM'26 ran on 19 to 20 November 2026 in Salt Lake City, jointly with IS26 and MDS26. The official siam.org page could not be read from this environment, so these skills follow the call as posted by the SDM publicity chairs on 30 March 2026 to a public mailing list, and say so. Research papers are at most eight pages including text and figures in the SIAM double-column LaTeX2e macro on U.S. Letter, with references and appendices unlimited but possibly unreviewed. Review is triple blind and violations mean rejection without review; an abstract is required a week before the paper; submissions go through OpenReview. The call has a dual-submission policy (arXiv allowed), an LLM policy with disclosure in the form, and a separate Doctoral Forum with a May application. It lists no rebuttal, artifact, talk, poster or camera-ready rule.

Call: https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html

Stored length: SDM'26: abstract 10 April 2026 and paper 17 April (AoE), decision early July, Doctoral Forum application 15 May, conference 19 to 20 November 2026. Maximum 8 pages including text and figures, SIAM double-column macro, U.S. Letter, triple blind, OpenReview, LLM use disclosed in the form. Read on 2026-12-15 from the call copy posted 30 March 2026 on a public mailing list.

| Skill | What it does |
|---|---|
| [sdm-topic-selection](skills/sdm-topic-selection/) | Use when deciding whether work fits SDM, the SIAM International Conference on Data Mining: original data mining algorithms and applications, machine learning and visual analytics, with a doctoral forum for students. Reports fit. Does not rank ideas. |
| [sdm-workflow](skills/sdm-workflow/) | Use when planning an SDM submission backward from the call: an abstract due a week before the paper, a decision in early July, a separate doctoral forum deadline, and a November conference. Does not set this year's dates. |
| [sdm-writing-style](skills/sdm-writing-style/) | Use when drafting an SDM paper: eight pages including all text and figures in the SIAM double-column LaTeX2e macro on U.S. Letter, anonymized, with LLM use disclosed. The call gives no section or wording rules. Does not write the text. |
| [sdm-related-work](skills/sdm-related-work/) | Use when positioning an SDM paper: original results only, a dual submission policy that bars similar published, accepted or parallel-submitted work, arXiv allowed, and anonymous treatment of your own prior work. Does not choose citations. |
| [sdm-experiments](skills/sdm-experiments/) | Use when designing and reporting SDM experiments: the call states no evaluation rules except that LLM-based methods or LLM comparisons need enough detail for transparency and reproducibility. Lists what to report in eight pages. Does not run experiments. |
| [sdm-reproducibility](skills/sdm-reproducibility/) | Use when preparing SDM results for repeatability: the call copy has no code or data policy, requires enough method detail when LLMs are used, and makes authors responsible for the originality and correctness of the paper. Does not host files. |
| [sdm-supplementary](skills/sdm-supplementary/) | Use when deciding what goes beyond SDM's eight pages: references and appendices are unlimited but may not be reviewed, and the call copy mentions no separate supplementary file. Says where each kind of content goes. Does not trim the paper. |
| [sdm-artifact](skills/sdm-artifact/) | Use when asked about SDM artifact evaluation: the call copy describes none. Says what is and is not stated and how to handle code under triple-blind review. Does not invent an artifact process. |
| [sdm-submission](skills/sdm-submission/) | Use when auditing the final SDM PDF: eight pages including text and figures, U.S. Letter, SIAM double-column macro, triple-blind anonymization with rejection without review for violations, and the LLM disclosure in the form. Reports blockers. Does not edit. |
| [sdm-review-process](skills/sdm-review-process/) | Use when anticipating SDM reviews: triple-blind review with rejection without review for violations, a dual submission policy, an early-July decision, and no review model, rebuttal or score scale in the call copy. Does not predict scores. |
| [sdm-author-response](skills/sdm-author-response/) | Use when answering SDM reviews: the call copy lists no rebuttal or author response. Says what is and is not stated. Does not write the response. |
| [sdm-camera-ready](skills/sdm-camera-ready/) | Use when preparing an accepted SDM paper: archival SIAM proceedings available on the SIAM site, and no camera-ready date, page extension, copyright or registration rule in the call copy. Reports blockers. Does not edit. |
| [sdm-oral](skills/sdm-oral/) | Use when preparing an SDM talk: the call copy mentions presentations, invited speakers, tutorials and workshops but states no talk length, format or presenter rule. Says what is and is not stated. Does not set the slot. |
| [sdm-poster](skills/sdm-poster/) | Use when asked about posters at SDM: the call copy describes no poster session, and the only other route it names is the Doctoral Forum for PhD students with a separate May application. Says what is and is not stated. Does not invent a poster process. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/sdm/skills/* ~/.claude/skills/
cp -R packs/sdm/skills/* ~/.agents/skills/
cp -R packs/sdm/skills/* ~/.gemini/config/skills/
```
