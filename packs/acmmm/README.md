# ACM Multimedia skills

The claim is about multimedia: image, video, audio, or a multimodal system, not a vision-only detection paper that belongs at CVPR. Out-of-scope papers may be desk-rejected. Tracks do not transfer. A dataset paper needs the dataset link available for review.

Call: https://2026.acmmm.org/site/author-instructions.html

| Skill | What it does |
|---|---|
| [acmmm-topic-selection](skills/acmmm-topic-selection/) | Use when deciding whether a paper belongs at ACM Multimedia rather than CVPR, SIGGRAPH, and ICME. Tests the claim against what ACM Multimedia reviews. Does not audit the PDF. |
| [acmmm-workflow](skills/acmmm-workflow/) | Use when ordering a ACM Multimedia paper from a frozen claim to the upload. Does not write the sections. |
| [acmmm-writing-style](skills/acmmm-writing-style/) | Use when revising sentences for a ACM Multimedia reviewer. Puts the claim on the first page. Does not count pages. |
| [acmmm-related-work](skills/acmmm-related-work/) | Use when writing ACM Multimedia related work. Keeps CVPR, SIGGRAPH, and ICME and third-person self-citation while the review copy is anonymous. Does not anonymize the bibliography unless the call says to. |
| [acmmm-experiments](skills/acmmm-experiments/) | Use when choosing evidence for one ACM Multimedia claim. Does not fill the submission form. |
| [acmmm-reproducibility](skills/acmmm-reproducibility/) | Use when recording the split, proof, or command behind a ACM Multimedia result. Marks unrun work as planned. |
| [acmmm-supplementary](skills/acmmm-supplementary/) | Use when splitting a ACM Multimedia paper from an appendix reviewers may skip. The main file has to carry the claim. |
| [acmmm-artifact](skills/acmmm-artifact/) | Use when preparing a ACM Multimedia review artifact and a later public release. Keeps identifying URLs out of an anonymous review PDF. |
| [acmmm-submission](skills/acmmm-submission/) | Use when auditing a ACM Multimedia PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper. |
| [acmmm-review-process](skills/acmmm-review-process/) | Use when reading ACM Multimedia reviews before any rewrite. Separates a factual error from a preference. Does not draft the response. |
| [acmmm-author-response](skills/acmmm-author-response/) | Use when ACM Multimedia has opened an author response or revision. Stays inside the posted limit and does not add a new claim. |
| [acmmm-camera-ready](skills/acmmm-camera-ready/) | Use after acceptance at ACM Multimedia to restore names and apply only the edits the response promised. Does not add a result. |
| [acmmm-oral](skills/acmmm-oral/) | Use when cutting an accepted ACM Multimedia paper into the assigned talk. Confirms the minutes before building slides. |
| [acmmm-poster](skills/acmmm-poster/) | Use when ACM Multimedia assigns a poster. Confirms the board before choosing a size. Does not build the talk. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/acmmm/skills/* ~/.claude/skills/
cp -R packs/acmmm/skills/* ~/.agents/skills/
cp -R packs/acmmm/skills/* ~/.gemini/config/skills/
```
