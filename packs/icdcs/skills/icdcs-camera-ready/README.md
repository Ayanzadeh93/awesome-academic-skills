# icdcs-camera-ready

Use when preparing an accepted ICDCS paper: author registration first, then the camera-ready upload and IEEE copyright form, eleven pages with no extra pages, and titles and authors identical to the reviewed version. Reports blockers. Does not edit.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-camera-ready/` | `~/.claude/skills/icdcs-camera-ready/` |
| Codex | `.agents/skills/icdcs-camera-ready/` | `~/.agents/skills/icdcs-camera-ready/` |
| Antigravity | `.agents/skills/icdcs-camera-ready/` | `~/.gemini/config/skills/icdcs-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
