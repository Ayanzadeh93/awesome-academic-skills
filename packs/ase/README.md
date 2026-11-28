# ASE skills

The claim is about automating software engineering: analysis, design, testing, or maintenance of software. A data-availability statement is required. For the submission version of the research track, that statement had to sit inside the page limit. For camera-ready, it does not.

Call: https://conf.researchr.org/track/ase-2026/ase-2026-submission-instructions-and-policies

| Skill | What it does |
|---|---|
| [ase-topic-selection](skills/ase-topic-selection/) | Use when deciding whether a paper belongs at ASE rather than ICSE, FSE, and ISSTA. Tests the claim against what ASE reviews. Does not audit the PDF. |
| [ase-workflow](skills/ase-workflow/) | Use when ordering a ASE paper from a frozen claim to the upload. Does not write the sections. |
| [ase-writing-style](skills/ase-writing-style/) | Use when revising sentences for a ASE reviewer. Puts the claim on the first page. Does not count pages. |
| [ase-related-work](skills/ase-related-work/) | Use when writing ASE related work. Keeps ICSE, FSE, and ISSTA and third-person self-citation while the review copy is anonymous. Does not anonymize the bibliography unless the call says to. |
| [ase-experiments](skills/ase-experiments/) | Use when choosing evidence for one ASE claim. Does not fill the submission form. |
| [ase-reproducibility](skills/ase-reproducibility/) | Use when recording the split, proof, or command behind a ASE result. Marks unrun work as planned. |
| [ase-supplementary](skills/ase-supplementary/) | Use when splitting a ASE paper from an appendix reviewers may skip. The main file has to carry the claim. |
| [ase-artifact](skills/ase-artifact/) | Use when preparing a ASE review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF. |
| [ase-submission](skills/ase-submission/) | Use when auditing a ASE PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper. |
| [ase-review-process](skills/ase-review-process/) | Use when reading ASE reviews before any rewrite. Separates a factual error from a preference. Does not draft the response. |
| [ase-author-response](skills/ase-author-response/) | Use when ASE has opened an author response or revision. Stays inside the posted limit and does not add a new claim. |
| [ase-camera-ready](skills/ase-camera-ready/) | Use after acceptance at ASE to restore names and apply only the edits the response promised. Does not add a result. |
| [ase-oral](skills/ase-oral/) | Use when cutting an accepted ASE paper into the assigned talk. Confirms the minutes before building slides. |
| [ase-poster](skills/ase-poster/) | Use when ASE assigns a poster. Confirms the board before choosing a size. Does not build the talk. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/ase/skills/* ~/.claude/skills/
cp -R packs/ase/skills/* ~/.agents/skills/
cp -R packs/ase/skills/* ~/.gemini/config/skills/
```
