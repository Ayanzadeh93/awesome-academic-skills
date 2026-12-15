# foga-artifact

Use when asked about artifacts at FOGA: the 2025 pages describe no artifact evaluation, badges or code policy. Says what is and is not stated and what to prepare anyway. Does not invent an artifact process.

Venue: **FOGA** (Evolutionary computation theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/foga-artifact/` | `~/.claude/skills/foga-artifact/` |
| Codex | `.agents/skills/foga-artifact/` | `~/.agents/skills/foga-artifact/` |
| Antigravity | `.agents/skills/foga-artifact/` | `~/.gemini/config/skills/foga-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/foga/skills/foga-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/foga/skills/foga-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/foga/skills/foga-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://naco.liacs.nl/foga2025/submission and to follow that page when they disagree.
