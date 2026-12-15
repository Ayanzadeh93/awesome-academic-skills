# esem-camera-ready

Use when preparing an accepted ESEM paper: camera-ready date, LIPIcs publication with CC BY 4.0, restoring names, the full-participant registration condition and the Data Availability section. Does not state a final page limit, which the call does not give.

Venue: **ESEM** (Empirical software engineering and measurement).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esem-camera-ready/` | `~/.claude/skills/esem-camera-ready/` |
| Codex | `.agents/skills/esem-camera-ready/` | `~/.agents/skills/esem-camera-ready/` |
| Antigravity | `.agents/skills/esem-camera-ready/` | `~/.gemini/config/skills/esem-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esem/skills/esem-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esem/skills/esem-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esem/skills/esem-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track and to follow that page when they disagree.
