# ASSETS skills

Conference skills for ASSETS (Accessibility). Fourteen skills, one folder each. Each folder has a `SKILL.md` for the agent, a `README.md` for the person installing it, and a `references/sources.md` file.

This pack does not copy the upstream journal-and-conference packs. Those packs already exist. This one is the conference checklist for the same stages, written to be installed on its own.

## What is different about ASSETS

Name who the work is for in specific terms. State how disabled people were involved. If they were only imagined users, say that. Do not frame the work as curing a person.

## Skills

| Skill | What it does |
|---|---|
| [assets-topic-selection](skills/assets-topic-selection/) | Decide whether this venue is the right place, or name a better one. |
| [assets-workflow](skills/assets-workflow/) | Order the work from a frozen claim through submission, response, and the meeting. |
| [assets-writing-style](skills/assets-writing-style/) | Write for how this venue's reviewers actually read. |
| [assets-related-work](skills/assets-related-work/) | Place the paper against this venue and its sibling venues. |
| [assets-experiments](skills/assets-experiments/) | Choose the evidence this venue expects for the claim. |
| [assets-reproducibility](skills/assets-reproducibility/) | Record what someone else needs in order to rerun the result. |
| [assets-supplementary](skills/assets-supplementary/) | Split the main paper from the file reviewers may skip. |
| [assets-artifact](skills/assets-artifact/) | Prepare the anonymous review artifact and the public release. |
| [assets-submission](skills/assets-submission/) | Audit the files against the live call before upload. |
| [assets-review-process](skills/assets-review-process/) | Read the reviews in the order that can change the decision. |
| [assets-author-response](skills/assets-author-response/) | Answer the reviews inside this venue's response format. |
| [assets-camera-ready](skills/assets-camera-ready/) | Turn the accepted paper into the version of record. |
| [assets-oral](skills/assets-oral/) | Cut the paper into this venue's talk slot. |
| [assets-poster](skills/assets-poster/) | Lay out this venue's poster after the live board size is confirmed. |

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
cp -R packs/assets/skills/* ~/.claude/skills/

# Codex
mkdir -p ~/.agents/skills
cp -R packs/assets/skills/* ~/.agents/skills/

# Antigravity
mkdir -p ~/.gemini/config/skills
cp -R packs/assets/skills/* ~/.gemini/config/skills/
```

Each skill README repeats these three paths for that skill alone.

Typical requests:

- Decide whether this venue is the right place, or name a better one. → `assets-topic-selection`
- Order the work from a frozen claim through submission, response, and the meeting. → `assets-workflow`
- Write for how this venue's reviewers actually read. → `assets-writing-style`
- Place the paper against this venue and its sibling venues. → `assets-related-work`

## Pack structure

```
packs/assets/
├── README.md
├── .claude-plugin/plugin.json
└── skills/
    └── assets-<stage>/
        ├── SKILL.md
        ├── README.md
        └── references/sources.md
```

The plugin file names the pack for a later Claude Code package. It is not published to a marketplace yet.

## Fact discipline

- Open https://www.sigaccess.org/ before a submission.
- Length stored here: No page limit is stored. No ASSETS writing pack was found in the catalogs checked. Open the current call.
- Response stored here: Read the current ASSETS response rule. Do not assume a CVPR one-page PDF.
- Poster stored here: Confirm the ASSETS poster instructions for that year.
- If the live page disagrees, the live page wins.

## Upstream, not included

- https://github.com/makeabilitylab/accessibility-literature-survey
- https://github.com/SimonZeng7108/ccf-conference-skills
- https://github.com/KalarisLabs/research-agent-skills

## License

MIT. See the repository `LICENSE`.
