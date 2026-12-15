# SOUPS skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about SOUPS

SOUPS is the USENIX Symposium on Usable Privacy and Security. The call these skills follow is the 2025 call, because the 2026 and later call pages returned 'Page not found'; the 2026 proceedings page shows the symposium on 24 to 26 August 2026 in Hannover. A paper must clearly relate to the human aspects of security or privacy, uses the SOUPS template and has at most 12 pages excluding acknowledgments, bibliography and appendices (camera-ready 12 plus up to 20 in total). Registration a week before the paper is mandatory, review is anonymous with early rejection of substantially negative papers and a short author response after the second round, and SoK and Replication papers carry title prefixes. Camera-ready needs embedded fonts, OCR, no page numbers, HotCRP certification and a consent to publish form; a paper talk is 15 minutes in total with 12 recommended; posters need a 2-page non-anonymous abstract and a draft poster. The calls describe no artifact evaluation and give no response length.

Call: https://www.usenix.org/conference/soups2025/call-for-papers

Stored length: At most 12 pages excluding acknowledgments, bibliography and appendices; camera-ready 12 plus 20 in total; SOUPS template; anonymous review. 2025 dates (23:59 AoE, firm): registration 6 February, paper 13 February, early rejection 20 March, response 17 to 24 April, notification 12 May, final files 9 June, symposium 10 to 12 August 2025 in Seattle. Read on 2026-12-15 from the 2025 call, presenter instructions and poster and lightning calls.

| Skill | What it does |
|---|---|
| [soups-topic-selection](skills/soups-topic-selection/) | Use when deciding whether a study fits SOUPS and which paper type to choose: the human-aspects scope rule, the 2025 topic list, SoK and Replication papers and the sibling posters, lightning talks and workshops. Reports fit. Does not rank ideas. |
| [soups-workflow](skills/soups-workflow/) | Use when planning a SOUPS submission backward from the deadlines: mandatory registration a week before the paper, the early-rejection round, the response week, notification and final files, with ethics clearance timed ahead. Does not set this year's dates. |
| [soups-writing-style](skills/soups-writing-style/) | Use when drafting or editing a SOUPS paper: the content the call requires, the abstract sentence on the contribution, inclusive and respectful framing, third-person self-citation, and title prefixes for SoK and Replication. Does not write the text. |
| [soups-related-work](skills/soups-related-work/) | Use when positioning a SOUPS paper: citing prior usable-security work, the SoK bar of a new taxonomy or argument beyond a survey, the replication rules to state why, differences and comparison, and the overlap note for related submissions. Does not choose citations. |
| [soups-experiments](skills/soups-experiments/) | Use when reporting a SOUPS study: the call accepts qualitative and quantitative methods and sets ethics expectations (consent, minimal risk, fair pay for crowdworkers, images of participants) but no statistical standard. Lists what to report. Does not run the study. |
| [soups-reproducibility](skills/soups-reproducibility/) | Use when making a SOUPS study replicable: the call's appendix rules for study materials, full non-shortened links, long-term archives such as osf.io or Dataverse, and the fact that reviewers need not read appendices. Does not host files. |
| [soups-supplementary](skills/soups-supplementary/) | Use when assembling SOUPS appendices and extra pages: unlimited pages for references and appendices at submission, the 12 and 20 page camera-ready limits, de-identified appendices and figures, and the rule that the paper stands alone. Does not trim the paper. |
| [soups-artifact](skills/soups-artifact/) | Use when asked about artifact evaluation at SOUPS: the call describes none and treats study materials as appendices linked to long-term archives. Says what is and is not stated. Does not invent a badge process. |
| [soups-submission](skills/soups-submission/) | Use when auditing the final SOUPS PDF before upload: the SOUPS template, 12 pages excluding acknowledgments, bibliography and appendices, anonymous title page and metadata, mandatory registration, overlap note and SoK or Replication title prefixes. Reports blockers. Does not edit. |
| [soups-review-process](skills/soups-review-process/) | Use when anticipating SOUPS reviews: anonymous review, scientific-quality judging, early rejection after substantially negative initial reviews, the conflict-of-interest definition with its two-year windows, ethics grounds for rejection and scope decided by the chairs. Does not predict outcomes. |
| [soups-author-response](skills/soups-author-response/) | Use when answering SOUPS reviews: the early-rejection appeal that must cite concrete factual disagreements, the short response after the second round of reviews, the one-week window and the rule that late responses are not accepted. Does not write the response. |
| [soups-camera-ready](skills/soups-camera-ready/) | Use when preparing an accepted SOUPS paper: the final PDF deadline, 12 plus 20 page limits, embedded fonts, OCR, no page numbers, HotCRP title-author-abstract certification, the consent to publish form and permissions for third-party images. Reports blockers. Does not edit. |
| [soups-oral](skills/soups-oral/) | Use when preparing a SOUPS paper talk: 15 minutes in total with a recommended 12 for the talk and 3 for questions, 16:9 slides saved locally, no laptop provided, one designated presenter and the separate 5-minute lightning talks. Does not write the talk. |
| [soups-poster](skills/soups-poster/) | Use when preparing a SOUPS poster: the 2025 call for a 2-page non-anonymous abstract plus a draft poster, the priority and regular deadlines, posters on recently published work, the ethics statement, and the requirement that an author presents. Does not design the poster. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/soups/skills/* ~/.claude/skills/
cp -R packs/soups/skills/* ~/.agents/skills/
cp -R packs/soups/skills/* ~/.gemini/config/skills/
```
