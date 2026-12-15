# mswim-oral

Use when preparing an MSWiM talk: the call states no talk length, format or remote policy, only the conference week in Paris. Says what is and is not stated and gives a plan. Does not set the slot.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-oral/` | `~/.claude/skills/mswim-oral/` |
| Codex | `.agents/skills/mswim-oral/` | `~/.agents/skills/mswim-oral/` |
| Antigravity | `.agents/skills/mswim-oral/` | `~/.gemini/config/skills/mswim-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
