# IEEE VIS skills

The claim is that a visual encoding helps a person see something. A model with a chart in the appendix is not a VIS paper. Name the task the reader can do with the picture.

Call: https://ieeevis.org/

| Skill | What it does |
|---|---|
| [vis-topic-selection](skills/vis-topic-selection/) | Use when deciding whether IEEE VIS is the right venue rather than CHI, EuroVis, and a graphics conference if the claim is rendering rather than how a person reads the picture. Stops if the claim belongs somewhere else. |
| [vis-workflow](skills/vis-workflow/) | Use when ordering a IEEE VIS paper from a frozen claim to the upload. Does not write the sections. |
| [vis-writing-style](skills/vis-writing-style/) | Use when revising sentences for a IEEE VIS reviewer. Does not check the PDF page count. |
| [vis-related-work](skills/vis-related-work/) | Use when drafting related work for IEEE VIS. Keeps CHI, EuroVis, and a graphics conference if the claim is rendering rather than how a person reads the picture and third-person self-citation. |
| [vis-experiments](skills/vis-experiments/) | Use when choosing the evidence for a IEEE VIS claim. Does not fill the submission form. |
| [vis-reproducibility](skills/vis-reproducibility/) | Use when recording the split, metric, and command behind a IEEE VIS result. |
| [vis-supplementary](skills/vis-supplementary/) | Use when splitting a IEEE VIS paper from extra material reviewers may skip. |
| [vis-artifact](skills/vis-artifact/) | Use when preparing an anonymous review artifact and a later public release for IEEE VIS. |
| [vis-submission](skills/vis-submission/) | Use when auditing a IEEE VIS manuscript before upload. Checks the live call, the template, and anonymity. |
| [vis-review-process](skills/vis-review-process/) | Use when reading IEEE VIS reviews before any rewrite. Does not draft the response. |
| [vis-author-response](skills/vis-author-response/) | Use when writing the IEEE VIS author response or revision. Stays inside the live limit and does not add a new claim. |
| [vis-camera-ready](skills/vis-camera-ready/) | Use after acceptance at IEEE VIS to restore names and apply only the edits the response promised. |
| [vis-oral](skills/vis-oral/) | Use when cutting an accepted IEEE VIS paper into the assigned talk slot. |
| [vis-poster](skills/vis-poster/) | Use when laying out a IEEE VIS poster or demo board. Confirms the format before choosing a size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/vis/skills/* ~/.claude/skills/
cp -R packs/vis/skills/* ~/.agents/skills/
cp -R packs/vis/skills/* ~/.gemini/config/skills/
```
