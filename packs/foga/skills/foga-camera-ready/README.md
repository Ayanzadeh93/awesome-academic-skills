# foga-camera-ready

Use when preparing an accepted FOGA paper: ACM sigconf template with the DOI, ISBN and conference lines from the copyright process, embedded Type 1 or TrueType fonts with no Type 3 (including matplotlib settings), mandatory CCS concepts and keywords, ORCID IDs. Reports blockers. Does not edit.

Venue: **FOGA** (Evolutionary computation theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/foga-camera-ready/` | `~/.claude/skills/foga-camera-ready/` |
| Codex | `.agents/skills/foga-camera-ready/` | `~/.agents/skills/foga-camera-ready/` |
| Antigravity | `.agents/skills/foga-camera-ready/` | `~/.gemini/config/skills/foga-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/foga/skills/foga-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/foga/skills/foga-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/foga/skills/foga-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://naco.liacs.nl/foga2025/submission and to follow that page when they disagree.
