# icdcs-workflow

Use when planning an ICDCS submission backward from the call: abstract and paper due the same day in January, an April notification, a May camera-ready, an in-person presenter and separate dates for posters, demos, industry events and the doctoral consortium. Does not set this year's dates.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-workflow/` | `~/.claude/skills/icdcs-workflow/` |
| Codex | `.agents/skills/icdcs-workflow/` | `~/.agents/skills/icdcs-workflow/` |
| Antigravity | `.agents/skills/icdcs-workflow/` | `~/.gemini/config/skills/icdcs-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
