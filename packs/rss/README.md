# RSS skills

RSS is a small robotics meeting. The claim has to be a scientific result about robots, not a benchmark tour. Demo papers may be shorter when the demo itself is the evidence.

Call: https://roboticsconference.org/information/authorinfo

| Skill | What it does |
|---|---|
| [rss-topic-selection](skills/rss-topic-selection/) | Use when deciding whether RSS is the right venue rather than ICRA, IROS, and CoRL. Stops if the claim belongs somewhere else. |
| [rss-workflow](skills/rss-workflow/) | Use when ordering a RSS paper from a frozen claim to the upload. Does not write the sections. |
| [rss-writing-style](skills/rss-writing-style/) | Use when revising sentences for a RSS reviewer. Does not check the PDF page count. |
| [rss-related-work](skills/rss-related-work/) | Use when drafting related work for RSS. Keeps ICRA, IROS, and CoRL and third-person self-citation. |
| [rss-experiments](skills/rss-experiments/) | Use when choosing the evidence for a RSS claim. Does not fill the submission form. |
| [rss-reproducibility](skills/rss-reproducibility/) | Use when recording the split, metric, and command behind a RSS result. |
| [rss-supplementary](skills/rss-supplementary/) | Use when splitting a RSS paper from extra material reviewers may skip. |
| [rss-artifact](skills/rss-artifact/) | Use when preparing an anonymous review artifact and a later public release for RSS. |
| [rss-submission](skills/rss-submission/) | Use when auditing a RSS manuscript before upload. Checks the live call, the template, and anonymity. |
| [rss-review-process](skills/rss-review-process/) | Use when reading RSS reviews before any rewrite. Does not draft the response. |
| [rss-author-response](skills/rss-author-response/) | Use when writing the RSS author response or revision. Stays inside the live limit and does not add a new claim. |
| [rss-camera-ready](skills/rss-camera-ready/) | Use after acceptance at RSS to restore names and apply only the edits the response promised. |
| [rss-oral](skills/rss-oral/) | Use when cutting an accepted RSS paper into the assigned talk slot. |
| [rss-poster](skills/rss-poster/) | Use when laying out a RSS poster or demo board. Confirms the format before choosing a size. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/rss/skills/* ~/.claude/skills/
cp -R packs/rss/skills/* ~/.agents/skills/
cp -R packs/rss/skills/* ~/.gemini/config/skills/
```
