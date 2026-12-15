# issre-oral

Use when preparing an ISSRE talk: the call states no talk length or format, lists industry-track talks and tool demos with a 1 to 2 page abstract, and requires presented papers for Xplore inclusion. Says what is and is not stated. Does not set the slot.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-oral/` | `~/.claude/skills/issre-oral/` |
| Codex | `.agents/skills/issre-oral/` | `~/.agents/skills/issre-oral/` |
| Antigravity | `.agents/skills/issre-oral/` | `~/.gemini/config/skills/issre-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
