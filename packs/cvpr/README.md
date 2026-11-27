# CVPR skills

Conference skills for CVPR (Computer vision). Fourteen skills, one folder each. Each folder has a `SKILL.md` for the agent, a `README.md` for the person installing it, and a `references/sources.md` file.

This pack does not copy the upstream journal-and-conference packs. Those packs already exist. This one is the conference checklist for the same stages, written to be installed on its own.

## What is different about CVPR

Reviewers see the teaser and the comparison before they trust the method. If the novelty is the application setting rather than the visual method, look at WACV.

## Skills

| Skill | What it does |
|---|---|
| [cvpr-topic-selection](skills/cvpr-topic-selection/) | Decide whether this venue is the right place, or name a better one. |
| [cvpr-workflow](skills/cvpr-workflow/) | Order the work from a frozen claim through submission, response, and the meeting. |
| [cvpr-writing-style](skills/cvpr-writing-style/) | Write for how this venue's reviewers actually read. |
| [cvpr-related-work](skills/cvpr-related-work/) | Place the paper against this venue and its sibling venues. |
| [cvpr-experiments](skills/cvpr-experiments/) | Choose the evidence this venue expects for the claim. |
| [cvpr-reproducibility](skills/cvpr-reproducibility/) | Record what someone else needs in order to rerun the result. |
| [cvpr-supplementary](skills/cvpr-supplementary/) | Split the main paper from the file reviewers may skip. |
| [cvpr-artifact](skills/cvpr-artifact/) | Prepare the anonymous review artifact and the public release. |
| [cvpr-submission](skills/cvpr-submission/) | Audit the files against the live call before upload. |
| [cvpr-review-process](skills/cvpr-review-process/) | Read the reviews in the order that can change the decision. |
| [cvpr-author-response](skills/cvpr-author-response/) | Answer the reviews inside this venue's response format. |
| [cvpr-camera-ready](skills/cvpr-camera-ready/) | Turn the accepted paper into the version of record. |
| [cvpr-oral](skills/cvpr-oral/) | Cut the paper into this venue's talk slot. |
| [cvpr-poster](skills/cvpr-poster/) | Lay out this venue's poster after the live board size is confirmed. |

## Install the whole pack

Install one skill, or copy every folder under `skills/`. Paths differ by agent. Restart the session after copying.

| Agent | Project folder | Personal folder |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |

From the repository root:

```bash
# Claude Code
mkdir -p ~/.claude/skills
cp -R packs/cvpr/skills/* ~/.claude/skills/

# Codex
mkdir -p ~/.agents/skills
cp -R packs/cvpr/skills/* ~/.agents/skills/

# Antigravity
mkdir -p ~/.gemini/config/skills
cp -R packs/cvpr/skills/* ~/.gemini/config/skills/
```

Each skill README repeats these three paths for that skill alone.

Typical requests:

- Decide whether this venue is the right place, or name a better one. → `cvpr-topic-selection`
- Order the work from a frozen claim through submission, response, and the meeting. → `cvpr-workflow`
- Write for how this venue's reviewers actually read. → `cvpr-writing-style`
- Place the paper against this venue and its sibling venues. → `cvpr-related-work`

## Pack structure

```
packs/cvpr/
├── README.md
├── .claude-plugin/plugin.json
└── skills/
    └── cvpr-<stage>/
        ├── SKILL.md
        ├── README.md
        └── references/sources.md
```

The plugin file names the pack for a later Claude Code package. It is not published to a marketplace yet.

## Fact discipline

- Open https://cvpr.thecvf.com/Conferences/2026/AuthorGuidelines before a submission.
- Length stored here: CVPR 2026 snapshot: 8 pages of main text. References sit outside the limit. The same snapshot does not add a camera-ready content page.
- Response stored here: One-page PDF in the CVPR 2026 snapshot, figures and references included, no external links.
- Poster stored here: Recent CVPR boards were 84 inches wide by 42 inches tall, landscape. Use that only after the current poster call confirms it.
- If the live page disagrees, the live page wins.

## Upstream, not included

- https://github.com/brycewang-stanford/Awesome-Journal-Skills
- https://github.com/SimonZeng7108/ccf-conference-skills
- https://github.com/KalarisLabs/research-agent-skills

## License

MIT. See the repository `LICENSE`.
