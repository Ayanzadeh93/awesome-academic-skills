# sdm-camera-ready

Use when preparing an accepted SDM paper: archival SIAM proceedings available on the SIAM site, and no camera-ready date, page extension, copyright or registration rule in the call copy. Reports blockers. Does not edit.

Venue: **SDM** (Data mining).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sdm-camera-ready/` | `~/.claude/skills/sdm-camera-ready/` |
| Codex | `.agents/skills/sdm-camera-ready/` | `~/.agents/skills/sdm-camera-ready/` |
| Antigravity | `.agents/skills/sdm-camera-ready/` | `~/.gemini/config/skills/sdm-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sdm/skills/sdm-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sdm/skills/sdm-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sdm/skills/sdm-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html and to follow that page when they disagree.
