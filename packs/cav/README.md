# CAV skills

The claim is computer-aided verification of hardware or software. A tool paper is a different track and is not anonymized. Artifact evaluation is invited after acceptance and is not required.

Call: http://conferences.i-cav.org/2026/cfp/

| Skill | What it does |
|---|---|
| [cav-topic-selection](skills/cav-topic-selection/) | Use when deciding whether a paper belongs at CAV rather than TACAS, PLDI, and FMCAD. Tests the claim against what CAV reviews. Does not audit the PDF. |
| [cav-workflow](skills/cav-workflow/) | Use when ordering a CAV paper from a frozen claim to the upload. Does not write the sections. |
| [cav-writing-style](skills/cav-writing-style/) | Use when revising sentences for a CAV reviewer. Puts the claim on the first page. Does not count pages. |
| [cav-related-work](skills/cav-related-work/) | Use when writing CAV related work. Keeps TACAS, PLDI, and FMCAD and third-person self-citation while the review copy is anonymous. Does not anonymize the bibliography unless the call says to. |
| [cav-experiments](skills/cav-experiments/) | Use when choosing evidence for one CAV claim. Does not fill the submission form. |
| [cav-reproducibility](skills/cav-reproducibility/) | Use when recording the split, proof, or command behind a CAV result. Marks unrun work as planned. |
| [cav-supplementary](skills/cav-supplementary/) | Use when splitting a CAV paper from an appendix reviewers may skip. The main file has to carry the claim. |
| [cav-artifact](skills/cav-artifact/) | Use when preparing a CAV review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF. |
| [cav-submission](skills/cav-submission/) | Use when auditing a CAV PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper. |
| [cav-review-process](skills/cav-review-process/) | Use when reading CAV reviews before any rewrite. Separates a factual error from a preference. Does not draft the response. |
| [cav-author-response](skills/cav-author-response/) | Use when CAV has opened an author response or revision. Stays inside the posted limit and does not add a new claim. |
| [cav-camera-ready](skills/cav-camera-ready/) | Use after acceptance at CAV to restore names and apply only the edits the response promised. Does not add a result. |
| [cav-oral](skills/cav-oral/) | Use when cutting an accepted CAV paper into the assigned talk. Confirms the minutes before building slides. |
| [cav-poster](skills/cav-poster/) | Use when CAV assigns a poster. Confirms the board before choosing a size. Does not build the talk. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/cav/skills/* ~/.claude/skills/
cp -R packs/cav/skills/* ~/.agents/skills/
cp -R packs/cav/skills/* ~/.gemini/config/skills/
```
