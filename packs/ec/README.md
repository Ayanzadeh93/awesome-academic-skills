# EC skills

The claim connects computation and economics: incentives, auctions, mechanism design, or a proved economic property of an algorithm. An empirical ML paper with no economic question belongs at an ML venue. Abstracts were due 2 February 2026 and full papers 9 February 2026. Confirm the year.

Call: https://ec26.sigecom.org/call-for-contributions-acm/papers/

| Skill | What it does |
|---|---|
| [ec-topic-selection](skills/ec-topic-selection/) | Use when deciding whether a paper belongs at EC rather than WINE, COLT, and AAAI. Tests the claim against what EC reviews. Does not audit the PDF. |
| [ec-workflow](skills/ec-workflow/) | Use when ordering a EC paper from a frozen claim to the upload. Does not write the sections. |
| [ec-writing-style](skills/ec-writing-style/) | Use when revising sentences for a EC reviewer. Puts the claim on the first page. Does not count pages. |
| [ec-related-work](skills/ec-related-work/) | Use when writing EC related work. Keeps WINE, COLT, and AAAI and third-person self-citation while the review copy is anonymous. Does not anonymize the bibliography unless the call says to. |
| [ec-experiments](skills/ec-experiments/) | Use when choosing evidence for one EC claim. Does not fill the submission form. |
| [ec-reproducibility](skills/ec-reproducibility/) | Use when recording the split, proof, or command behind a EC result. Marks unrun work as planned. |
| [ec-supplementary](skills/ec-supplementary/) | Use when splitting a EC paper from an appendix reviewers may skip. The main file has to carry the claim. |
| [ec-artifact](skills/ec-artifact/) | Use when preparing a EC review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF. |
| [ec-submission](skills/ec-submission/) | Use when auditing a EC PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper. |
| [ec-review-process](skills/ec-review-process/) | Use when reading EC reviews before any rewrite. Separates a factual error from a preference. Does not draft the response. |
| [ec-author-response](skills/ec-author-response/) | Use when EC has opened an author response or revision. Stays inside the posted limit and does not add a new claim. |
| [ec-camera-ready](skills/ec-camera-ready/) | Use after acceptance at EC to restore names and apply only the edits the response promised. Does not add a result. |
| [ec-oral](skills/ec-oral/) | Use when cutting an accepted EC paper into the assigned talk. Confirms the minutes before building slides. |
| [ec-poster](skills/ec-poster/) | Use when EC assigns a poster. Confirms the board before choosing a size. Does not build the talk. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/ec/skills/* ~/.claude/skills/
cp -R packs/ec/skills/* ~/.agents/skills/
cp -R packs/ec/skills/* ~/.gemini/config/skills/
```
