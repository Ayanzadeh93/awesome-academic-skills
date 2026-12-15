# rtas-camera-ready

Use when preparing the RTAS camera-ready due 30 March 2027: up to 12 pages of technical content, acknowledgments and references beyond, ORCID iDs, AI disclosure, IEEE Xplore proceedings and an in-person presenter. Does not state a source or copyright procedure.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-camera-ready/` | `~/.claude/skills/rtas-camera-ready/` |
| Codex | `.agents/skills/rtas-camera-ready/` | `~/.agents/skills/rtas-camera-ready/` |
| Antigravity | `.agents/skills/rtas-camera-ready/` | `~/.gemini/config/skills/rtas-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
