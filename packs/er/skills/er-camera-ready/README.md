# er-camera-ready

Use when preparing an accepted ER paper: the 28 July 2026 camera-ready date, Springer LNCS proceedings, author registration by 9 August, an in-person presenter and the invitation to a Data & Knowledge Engineering special issue. The call gives no final page limit. Does not state one.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-camera-ready/` | `~/.claude/skills/er-camera-ready/` |
| Codex | `.agents/skills/er-camera-ready/` | `~/.agents/skills/er-camera-ready/` |
| Antigravity | `.agents/skills/er-camera-ready/` | `~/.gemini/config/skills/er-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
