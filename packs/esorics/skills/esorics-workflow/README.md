# esorics-workflow

Use when planning an ESORICS submission backward from the call: one listed deadline for both abstract and paper, updating allowed until it, and no notification, rebuttal or camera-ready date in the call text. Does not set this year's dates.

Venue: **ESORICS** (Computer security and privacy).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esorics-workflow/` | `~/.claude/skills/esorics-workflow/` |
| Codex | `.agents/skills/esorics-workflow/` | `~/.agents/skills/esorics-workflow/` |
| Antigravity | `.agents/skills/esorics-workflow/` | `~/.gemini/config/skills/esorics-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esorics/skills/esorics-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esorics/skills/esorics-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esorics/skills/esorics-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ESORICS-2026 and to follow that page when they disagree.
