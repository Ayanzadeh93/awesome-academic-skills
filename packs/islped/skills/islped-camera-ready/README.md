# islped-camera-ready

Use when preparing an accepted ISLPED paper: the 15 June 2026 deadline, camera-ready instructions posted separately, ACM/IEEE proceedings, at least one full registration per paper, and the Industrial Design and Design Contest variants. The call gives no final page limit. Does not state one.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-camera-ready/` | `~/.claude/skills/islped-camera-ready/` |
| Codex | `.agents/skills/islped-camera-ready/` | `~/.agents/skills/islped-camera-ready/` |
| Antigravity | `.agents/skills/islped-camera-ready/` | `~/.gemini/config/skills/islped-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
