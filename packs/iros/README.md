# IROS skills

Say what the robot or the system does. A simulation-only result has to be labeled as simulation. A 1-minute video, at most 10 MB, MPG, MPEG, or MP4, is optional. The 2026 call set the video re-upload at 5 March 2026, 23:59 PST. Confirm the year.

Call: https://2026.ieee-iros.org/contribute/call-for-papers/

| Skill | What it does |
|---|---|
| [iros-topic-selection](skills/iros-topic-selection/) | Use when deciding whether IROS is the right venue rather than ICRA, RSS, and CoRL. Stops if the claim belongs somewhere else. |
| [iros-workflow](skills/iros-workflow/) | Use when ordering a IROS paper from a frozen claim to the upload. Does not write the sections. |
| [iros-writing-style](skills/iros-writing-style/) | Use when revising sentences for a IROS reviewer. Does not check the PDF page count. |
| [iros-related-work](skills/iros-related-work/) | Use when drafting related work for IROS. Keeps ICRA, RSS, and CoRL and third-person self-citation. |
| [iros-experiments](skills/iros-experiments/) | Use when choosing the evidence for a IROS claim. Does not fill the submission form. |
| [iros-reproducibility](skills/iros-reproducibility/) | Use when recording the split, metric, and command behind a IROS result. |
| [iros-supplementary](skills/iros-supplementary/) | Use when splitting a IROS paper from extra material reviewers may skip. |
| [iros-artifact](skills/iros-artifact/) | Use when preparing an anonymous review artifact and a later public release for IROS. |
| [iros-submission](skills/iros-submission/) | Use when auditing a IROS manuscript before upload. Checks the live call, the template, and anonymity. |
| [iros-review-process](skills/iros-review-process/) | Use when reading IROS reviews before any rewrite. Does not draft the response. |
| [iros-author-response](skills/iros-author-response/) | Use when writing the IROS author response or revision. Stays inside the live limit and does not add a new claim. |
| [iros-camera-ready](skills/iros-camera-ready/) | Use after acceptance at IROS to restore names and apply only the edits the response promised. |
| [iros-oral](skills/iros-oral/) | Use when cutting an accepted IROS paper into the assigned talk slot. |
| [iros-poster](skills/iros-poster/) | Use when laying out a IROS poster or demo board. Confirms the format before choosing a size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/iros/skills/* ~/.claude/skills/
cp -R packs/iros/skills/* ~/.agents/skills/
cp -R packs/iros/skills/* ~/.gemini/config/skills/
```
