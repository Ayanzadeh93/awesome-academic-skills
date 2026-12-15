# gd-artifact

Use when a GD submission has a tool, library or dataset and you ask whether an artifact track exists. The 2026 call describes none, though Track 2 welcomes tools and libraries, so this covers describing them in the paper and the contest. Does not invent a badge.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-artifact/` | `~/.claude/skills/gd-artifact/` |
| Codex | `.agents/skills/gd-artifact/` | `~/.agents/skills/gd-artifact/` |
| Antigravity | `.agents/skills/gd-artifact/` | `~/.gemini/config/skills/gd-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
