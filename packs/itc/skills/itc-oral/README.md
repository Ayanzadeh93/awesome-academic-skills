# itc-oral

Use when preparing an ITC talk: slides in .pptx collected on site at least three hours before the session, no talk length stated in the calls, and the program for the week. Does not set the slot.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-oral/` | `~/.claude/skills/itc-oral/` |
| Codex | `.agents/skills/itc-oral/` | `~/.agents/skills/itc-oral/` |
| Antigravity | `.agents/skills/itc-oral/` | `~/.gemini/config/skills/itc-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
