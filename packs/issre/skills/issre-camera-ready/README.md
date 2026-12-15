# issre-camera-ready

Use when preparing an accepted ISSRE paper: the 19 August camera-ready and registration deadline, IEEE Computer Society publishing and Xplore submission, and the absence of a template, copyright or presenter rule in the call text. Reports blockers. Does not edit.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-camera-ready/` | `~/.claude/skills/issre-camera-ready/` |
| Codex | `.agents/skills/issre-camera-ready/` | `~/.agents/skills/issre-camera-ready/` |
| Antigravity | `.agents/skills/issre-camera-ready/` | `~/.gemini/config/skills/issre-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
