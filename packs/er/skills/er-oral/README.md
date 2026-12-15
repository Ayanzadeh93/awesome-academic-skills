# er-oral

Use when preparing an ER talk: the main-track call states no talk length or schedule, while the posters and demos call requires a one-minute teaser and physical presence, and tutorials run 90 or 180 minutes. Does not set the slot.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-oral/` | `~/.claude/skills/er-oral/` |
| Codex | `.agents/skills/er-oral/` | `~/.agents/skills/er-oral/` |
| Antigravity | `.agents/skills/er-oral/` | `~/.gemini/config/skills/er-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
