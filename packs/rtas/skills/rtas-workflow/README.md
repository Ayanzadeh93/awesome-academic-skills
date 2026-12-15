# rtas-workflow

Use when planning an RTAS submission cycle with the 2027 dates as a template: firm deadline 5 November 2026, rebuttal 11-15 January, notification 28 January, camera-ready 30 March, conference 17-20 May. Builds a backward plan. Does not state next edition's dates.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-workflow/` | `~/.claude/skills/rtas-workflow/` |
| Codex | `.agents/skills/rtas-workflow/` | `~/.agents/skills/rtas-workflow/` |
| Antigravity | `.agents/skills/rtas-workflow/` | `~/.gemini/config/skills/rtas-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
