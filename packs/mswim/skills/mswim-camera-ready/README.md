# mswim-camera-ready

Use when preparing an accepted MSWiM paper: the EasyChair call gives no camera-ready date, template, page limit, copyright or presenter rule, so this skill lists what to confirm and gives a hygiene sweep. Reports blockers. Does not edit.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-camera-ready/` | `~/.claude/skills/mswim-camera-ready/` |
| Codex | `.agents/skills/mswim-camera-ready/` | `~/.agents/skills/mswim-camera-ready/` |
| Antigravity | `.agents/skills/mswim-camera-ready/` | `~/.gemini/config/skills/mswim-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
