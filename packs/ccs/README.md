# CCS skills

The claim needs an adversary, a defense, a measurement of a real system, or a proof about security or privacy. A performance paper with no security claim belongs at a systems venue.

Call: https://www.sigsac.org/

| Skill | What it does |
|---|---|
| [ccs-topic-selection](skills/ccs-topic-selection/) | Use when deciding whether a paper belongs at CCS rather than IEEE S&P, USENIX Security, and NDSS. Tests the claim against what CCS reviews. Does not audit the PDF. |
| [ccs-workflow](skills/ccs-workflow/) | Use when ordering a CCS paper from a frozen claim to the upload. Does not write the sections. |
| [ccs-writing-style](skills/ccs-writing-style/) | Use when revising sentences for a CCS reviewer. Puts the claim on the first page. Does not count pages. |
| [ccs-related-work](skills/ccs-related-work/) | Use when writing CCS related work. Keeps IEEE S&P, USENIX Security, and NDSS and third-person self-citation while the review copy is anonymous. Does not anonymize the bibliography unless the call says to. |
| [ccs-experiments](skills/ccs-experiments/) | Use when choosing evidence for one CCS claim. Does not fill the submission form. |
| [ccs-reproducibility](skills/ccs-reproducibility/) | Use when recording the split, proof, or command behind a CCS result. Marks unrun work as planned. |
| [ccs-supplementary](skills/ccs-supplementary/) | Use when splitting a CCS paper from an appendix reviewers may skip. The main file has to carry the claim. |
| [ccs-artifact](skills/ccs-artifact/) | Use when preparing a CCS review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF. |
| [ccs-submission](skills/ccs-submission/) | Use when auditing a CCS PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper. |
| [ccs-review-process](skills/ccs-review-process/) | Use when reading CCS reviews before any rewrite. Separates a factual error from a preference. Does not draft the response. |
| [ccs-author-response](skills/ccs-author-response/) | Use when CCS has opened an author response or revision. Stays inside the posted limit and does not add a new claim. |
| [ccs-camera-ready](skills/ccs-camera-ready/) | Use after acceptance at CCS to restore names and apply only the edits the response promised. Does not add a result. |
| [ccs-oral](skills/ccs-oral/) | Use when cutting an accepted CCS paper into the assigned talk. Confirms the minutes before building slides. |
| [ccs-poster](skills/ccs-poster/) | Use when CCS assigns a poster. Confirms the board before choosing a size. Does not build the talk. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/ccs/skills/* ~/.claude/skills/
cp -R packs/ccs/skills/* ~/.agents/skills/
cp -R packs/ccs/skills/* ~/.gemini/config/skills/
```
