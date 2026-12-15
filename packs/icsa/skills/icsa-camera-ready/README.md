# icsa-camera-ready

Use when preparing an accepted ICSA paper: the 11 January 2027 camera-ready date, IEEE Xplore publication, restoring names, registration and in-person presentation. Does not state a final page limit or copyright form, which the call does not give.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-camera-ready/` | `~/.claude/skills/icsa-camera-ready/` |
| Codex | `.agents/skills/icsa-camera-ready/` | `~/.agents/skills/icsa-camera-ready/` |
| Antigravity | `.agents/skills/icsa-camera-ready/` | `~/.gemini/config/skills/icsa-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
