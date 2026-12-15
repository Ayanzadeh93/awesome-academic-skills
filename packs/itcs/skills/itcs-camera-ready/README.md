# itcs-camera-ready

Use when preparing an accepted ITCS paper: the LIPIcs electronic proceedings, the one-page abstract option on request to the PC chair, the full version posted online before the conference, the AI Disclosure and an in-person presenter. The page gives no camera-ready date or page limit. Does not state them.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-camera-ready/` | `~/.claude/skills/itcs-camera-ready/` |
| Codex | `.agents/skills/itcs-camera-ready/` | `~/.agents/skills/itcs-camera-ready/` |
| Antigravity | `.agents/skills/itcs-camera-ready/` | `~/.gemini/config/skills/itcs-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
