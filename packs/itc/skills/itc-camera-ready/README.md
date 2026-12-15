# itc-camera-ready

Use when preparing an accepted ITC paper: the IEEE Xplore approval steps sent directly to authors, IEEE-approved templates, the slides delivered on site and the absence of a stated camera-ready date or final page limit in the calls. Does not state them.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-camera-ready/` | `~/.claude/skills/itc-camera-ready/` |
| Codex | `.agents/skills/itc-camera-ready/` | `~/.agents/skills/itc-camera-ready/` |
| Antigravity | `.agents/skills/itc-camera-ready/` | `~/.gemini/config/skills/itc-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
