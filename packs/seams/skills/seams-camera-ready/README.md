# seams-camera-ready

Use when preparing an accepted SEAMS paper: the 29 January 2027 camera-ready date, IEEE and ACM digital library publication, restoring names, ORCIDs and the human-participants declaration. Does not state a final page limit or copyright form, which the call text read here does not give.

Venue: **SEAMS** (Self-adaptive and self-managing systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/seams-camera-ready/` | `~/.claude/skills/seams-camera-ready/` |
| Codex | `.agents/skills/seams-camera-ready/` | `~/.agents/skills/seams-camera-ready/` |
| Antigravity | `.agents/skills/seams-camera-ready/` | `~/.gemini/config/skills/seams-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/seams/skills/seams-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/seams/skills/seams-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/seams/skills/seams-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/seams-2027/seams-2027-research-track and to follow that page when they disagree.
