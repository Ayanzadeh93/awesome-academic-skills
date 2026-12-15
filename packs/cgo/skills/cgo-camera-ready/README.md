# cgo-camera-ready

Use when preparing the CGO 2027 camera-ready: ACM Open Access and APC rules, ORCIDs, the official publication date and patents, artifact appendix and badges, and removing the Tool or Practical prefix. Does not state a camera-ready date or page limit, which the pages read do not give.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-camera-ready/` | `~/.claude/skills/cgo-camera-ready/` |
| Codex | `.agents/skills/cgo-camera-ready/` | `~/.agents/skills/cgo-camera-ready/` |
| Antigravity | `.agents/skills/cgo-camera-ready/` | `~/.gemini/config/skills/cgo-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
