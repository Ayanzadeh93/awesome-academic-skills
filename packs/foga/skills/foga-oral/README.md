# foga-oral

Use when preparing a FOGA talk: the pages describe a single-track workshop with a full program but give no talk length or slide rules. Says what is and is not stated and gives a plan. Does not set the slot.

Venue: **FOGA** (Evolutionary computation theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/foga-oral/` | `~/.claude/skills/foga-oral/` |
| Codex | `.agents/skills/foga-oral/` | `~/.agents/skills/foga-oral/` |
| Antigravity | `.agents/skills/foga-oral/` | `~/.gemini/config/skills/foga-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/foga/skills/foga-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/foga/skills/foga-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/foga/skills/foga-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://naco.liacs.nl/foga2025/submission and to follow that page when they disagree.
