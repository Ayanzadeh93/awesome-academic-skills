# rtas-poster

Use when a RTAS programme asks for a poster. The 2027 pages describe no poster session, and list a BP (Brief Presentation) deadline without defining it, so this gives a one-page layout for a timing result as advice and defers to the organizers. Does not state a poster size.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-poster/` | `~/.claude/skills/rtas-poster/` |
| Codex | `.agents/skills/rtas-poster/` | `~/.agents/skills/rtas-poster/` |
| Antigravity | `.agents/skills/rtas-poster/` | `~/.gemini/config/skills/rtas-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
