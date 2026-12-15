# er-workflow

Use when planning an ER submission against the 2026 schedule: a mandatory abstract, the paper, notification, camera-ready and author registration, plus the dates of the posters, doctoral, tutorial, panel and workshop tracks. Plans backwards from the dates. Does not write the paper.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-workflow/` | `~/.claude/skills/er-workflow/` |
| Codex | `.agents/skills/er-workflow/` | `~/.agents/skills/er-workflow/` |
| Antigravity | `.agents/skills/er-workflow/` | `~/.gemini/config/skills/er-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
