# icsoc-camera-ready

Use when preparing an accepted ICSOC paper: full papers up to 15 pages and short papers at most 8, Springer LNCS camera-ready instructions, an identified presenting author registered by the camera-ready date, and LNCS proceedings. Does not state AI or copyright procedures that the call omits.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-camera-ready/` | `~/.claude/skills/icsoc-camera-ready/` |
| Codex | `.agents/skills/icsoc-camera-ready/` | `~/.agents/skills/icsoc-camera-ready/` |
| Antigravity | `.agents/skills/icsoc-camera-ready/` | `~/.gemini/config/skills/icsoc-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
