# COLT skills

The claim is a theoretical result about learning. An empirical benchmark with no theorem is an ICML or NeurIPS paper. Experiments may support the theory. They do not replace the proof.

Call: https://learningtheory.org/colt2026/cfp.html

| Skill | What it does |
|---|---|
| [colt-topic-selection](skills/colt-topic-selection/) | Use when deciding whether a paper belongs at COLT rather than NeurIPS, ICML, and STOC. Tests the claim against what COLT reviews. Does not audit the PDF. |
| [colt-workflow](skills/colt-workflow/) | Use when ordering a COLT paper from a frozen claim to the upload. Does not write the sections. |
| [colt-writing-style](skills/colt-writing-style/) | Use when revising sentences for a COLT reviewer. Puts the claim on the first page. Does not count pages. |
| [colt-related-work](skills/colt-related-work/) | Use when writing COLT related work. Keeps NeurIPS, ICML, and STOC and third-person self-citation while the review copy is anonymous. Does not anonymize the bibliography unless the call says to. |
| [colt-experiments](skills/colt-experiments/) | Use when choosing evidence for one COLT claim. Does not fill the submission form. |
| [colt-reproducibility](skills/colt-reproducibility/) | Use when recording the split, proof, or command behind a COLT result. Marks unrun work as planned. |
| [colt-supplementary](skills/colt-supplementary/) | Use when splitting a COLT paper from an appendix reviewers may skip. The main file has to carry the claim. |
| [colt-artifact](skills/colt-artifact/) | Use when preparing a COLT review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF. |
| [colt-submission](skills/colt-submission/) | Use when auditing a COLT PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper. |
| [colt-review-process](skills/colt-review-process/) | Use when reading COLT reviews before any rewrite. Separates a factual error from a preference. Does not draft the response. |
| [colt-author-response](skills/colt-author-response/) | Use when COLT has opened an author response or revision. Stays inside the posted limit and does not add a new claim. |
| [colt-camera-ready](skills/colt-camera-ready/) | Use after acceptance at COLT to restore names and apply only the edits the response promised. Does not add a result. |
| [colt-oral](skills/colt-oral/) | Use when cutting an accepted COLT paper into the assigned talk. Confirms the minutes before building slides. |
| [colt-poster](skills/colt-poster/) | Use when COLT assigns a poster. Confirms the board before choosing a size. Does not build the talk. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/colt/skills/* ~/.claude/skills/
cp -R packs/colt/skills/* ~/.agents/skills/
cp -R packs/colt/skills/* ~/.gemini/config/skills/
```
