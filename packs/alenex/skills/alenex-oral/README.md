# alenex-oral

Use when preparing an ALENEX talk: the call states no talk length, format or remote policy, only that the symposium runs jointly with SODA and SOSA. Says what is and is not stated and gives a plan for a talk. Does not set the slot.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-oral/` | `~/.claude/skills/alenex-oral/` |
| Codex | `.agents/skills/alenex-oral/` | `~/.agents/skills/alenex-oral/` |
| Antigravity | `.agents/skills/alenex-oral/` | `~/.gemini/config/skills/alenex-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
