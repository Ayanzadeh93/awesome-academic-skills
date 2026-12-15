# cp-camera-ready

Use when preparing the CP camera-ready: LIPIcs proceedings, the 7 May 2026 deadline as a template, restoring identity, adding the archived artifact link and checking the AI rule. Does not state a camera-ready page limit, which the call does not give.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-camera-ready/` | `~/.claude/skills/cp-camera-ready/` |
| Codex | `.agents/skills/cp-camera-ready/` | `~/.agents/skills/cp-camera-ready/` |
| Antigravity | `.agents/skills/cp-camera-ready/` | `~/.gemini/config/skills/cp-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
