# icst-camera-ready

Use when preparing an accepted ICST paper: the 18 March 2027 camera-ready date, restoring names, the AI disclosure, registration and in-person presentation. Does not state a final page limit or publisher form, which the call does not give.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-camera-ready/` | `~/.claude/skills/icst-camera-ready/` |
| Codex | `.agents/skills/icst-camera-ready/` | `~/.agents/skills/icst-camera-ready/` |
| Antigravity | `.agents/skills/icst-camera-ready/` | `~/.gemini/config/skills/icst-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
