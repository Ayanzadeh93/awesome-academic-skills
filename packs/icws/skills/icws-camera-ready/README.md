# icws-camera-ready

Use when preparing an accepted ICWS paper: the IEEE camera-ready template, the camera-ready and registration date, a paper designator on every registration, the copyright release with optional Open Access, an AI-content disclosure and IEEE compliance checks. Does not state procedures the pages omit.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-camera-ready/` | `~/.claude/skills/icws-camera-ready/` |
| Codex | `.agents/skills/icws-camera-ready/` | `~/.agents/skills/icws-camera-ready/` |
| Antigravity | `.agents/skills/icws-camera-ready/` | `~/.gemini/config/skills/icws-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
