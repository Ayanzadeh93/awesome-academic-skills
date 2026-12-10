# aied-camera-ready

Use when preparing an accepted AIED paper for Springer LNAI: ORCIDs, restoring names, camera-ready by 21 April 2027, one on-site registration per paper and a presenter in Adelaide. Does not state a camera-ready page limit or licence, which the call does not give.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-camera-ready/` | `~/.claude/skills/aied-camera-ready/` |
| Codex | `.agents/skills/aied-camera-ready/` | `~/.agents/skills/aied-camera-ready/` |
| Antigravity | `.agents/skills/aied-camera-ready/` | `~/.gemini/config/skills/aied-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
