# alenex-camera-ready

Use when preparing an accepted ALENEX paper: the same double-column macro, title and abstract folded into the body, 12 pages including them then unlimited references, a public full version for material that does not fit, and the artifact evaluation option. Reports blockers. Does not edit.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-camera-ready/` | `~/.claude/skills/alenex-camera-ready/` |
| Codex | `.agents/skills/alenex-camera-ready/` | `~/.agents/skills/alenex-camera-ready/` |
| Antigravity | `.agents/skills/alenex-camera-ready/` | `~/.gemini/config/skills/alenex-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
