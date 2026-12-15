# icsoc-poster

Use when asked about posters at ICSOC: the 2026 calls describe research, industry, demos and resources, PhD symposium and artifact tracks but no poster session. This skill says what is not stated, what the nearest tracks require and where to ask. Does not invent a poster track.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-poster/` | `~/.claude/skills/icsoc-poster/` |
| Codex | `.agents/skills/icsoc-poster/` | `~/.agents/skills/icsoc-poster/` |
| Antigravity | `.agents/skills/icsoc-poster/` | `~/.gemini/config/skills/icsoc-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
