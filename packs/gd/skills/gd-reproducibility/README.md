# gd-reproducibility

Use when making a GD paper verifiable: fully substantiated claims in the text or a marked appendix, defined drawing conventions and measures, datasets and code described, and the AI and user-study declarations. The call has no checklist. Does not run a checker.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-reproducibility/` | `~/.claude/skills/gd-reproducibility/` |
| Codex | `.agents/skills/gd-reproducibility/` | `~/.agents/skills/gd-reproducibility/` |
| Antigravity | `.agents/skills/gd-reproducibility/` | `~/.gemini/config/skills/gd-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
