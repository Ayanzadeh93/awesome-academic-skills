# esorics-oral

Use when preparing an ESORICS talk: the call text states no talk length, format or presenter rule, and mentions a technical program with invited talks and collocated workshops. Says what is and is not stated. Does not set the slot.

Venue: **ESORICS** (Computer security and privacy).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esorics-oral/` | `~/.claude/skills/esorics-oral/` |
| Codex | `.agents/skills/esorics-oral/` | `~/.agents/skills/esorics-oral/` |
| Antigravity | `.agents/skills/esorics-oral/` | `~/.gemini/config/skills/esorics-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esorics/skills/esorics-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esorics/skills/esorics-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esorics/skills/esorics-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ESORICS-2026 and to follow that page when they disagree.
