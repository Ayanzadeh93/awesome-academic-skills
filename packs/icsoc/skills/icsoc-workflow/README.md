# icsoc-workflow

Use when planning an ICSOC submission against the 2026 two-route schedule: an early round with revision, or the regular round with a hard deadline, then notification, camera-ready, registration and the optional artifact paper. Plans backwards from the dates. Does not write the paper.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-workflow/` | `~/.claude/skills/icsoc-workflow/` |
| Codex | `.agents/skills/icsoc-workflow/` | `~/.agents/skills/icsoc-workflow/` |
| Antigravity | `.agents/skills/icsoc-workflow/` | `~/.gemini/config/skills/icsoc-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
