# ASPLOS skills

The claim crosses architecture, languages, or operating systems. A pure theory proof belongs at a theory venue. A chip-only design-automation paper belongs at DAC. The submission has to be self-contained in the 11 pages.

Call: https://www.asplos-conference.org/asplos2026/cfp/

| Skill | What it does |
|---|---|
| [asplos-topic-selection](skills/asplos-topic-selection/) | Use when deciding whether a paper belongs at ASPLOS rather than ISCA, OSDI, and PLDI. Tests the claim against what ASPLOS reviews. Does not audit the PDF. |
| [asplos-workflow](skills/asplos-workflow/) | Use when ordering a ASPLOS paper from a frozen claim to the upload. Does not write the sections. |
| [asplos-writing-style](skills/asplos-writing-style/) | Use when revising sentences for a ASPLOS reviewer. Puts the claim on the first page. Does not count pages. |
| [asplos-related-work](skills/asplos-related-work/) | Use when writing ASPLOS related work. Keeps ISCA, OSDI, and PLDI and third-person self-citation while the review copy is anonymous. Does not anonymize the bibliography unless the call says to. |
| [asplos-experiments](skills/asplos-experiments/) | Use when choosing evidence for one ASPLOS claim. Does not fill the submission form. |
| [asplos-reproducibility](skills/asplos-reproducibility/) | Use when recording the split, proof, or command behind a ASPLOS result. Marks unrun work as planned. |
| [asplos-supplementary](skills/asplos-supplementary/) | Use when splitting a ASPLOS paper from an appendix reviewers may skip. The main file has to carry the claim. |
| [asplos-artifact](skills/asplos-artifact/) | Use when preparing a ASPLOS review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF. |
| [asplos-submission](skills/asplos-submission/) | Use when auditing a ASPLOS PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper. |
| [asplos-review-process](skills/asplos-review-process/) | Use when reading ASPLOS reviews before any rewrite. Separates a factual error from a preference. Does not draft the response. |
| [asplos-author-response](skills/asplos-author-response/) | Use when ASPLOS has opened an author response or revision. Stays inside the posted limit and does not add a new claim. |
| [asplos-camera-ready](skills/asplos-camera-ready/) | Use after acceptance at ASPLOS to restore names and apply only the edits the response promised. Does not add a result. |
| [asplos-oral](skills/asplos-oral/) | Use when cutting an accepted ASPLOS paper into the assigned talk. Confirms the minutes before building slides. |
| [asplos-poster](skills/asplos-poster/) | Use when ASPLOS assigns a poster. Confirms the board before choosing a size. Does not build the talk. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/asplos/skills/* ~/.claude/skills/
cp -R packs/asplos/skills/* ~/.agents/skills/
cp -R packs/asplos/skills/* ~/.gemini/config/skills/
```
