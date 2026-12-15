# rtas-artifact

Use when deciding on the optional RTAS artifact evaluation for an accepted paper: deadline 18 February 2027, a repeatability package, anonymous GitHub repositories suggested. The pages describe no criteria, badges or committee, so this is limited advice. Does not invent a badge.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-artifact/` | `~/.claude/skills/rtas-artifact/` |
| Codex | `.agents/skills/rtas-artifact/` | `~/.agents/skills/rtas-artifact/` |
| Antigravity | `.agents/skills/rtas-artifact/` | `~/.gemini/config/skills/rtas-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
