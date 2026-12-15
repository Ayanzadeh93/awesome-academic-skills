# icsoc-oral

Use when preparing an ICSOC talk: at least one author must attend and present each accepted paper, the call states no talk length, and demos need a video of at most 5 minutes with a Best Demonstration Award. Does not set the slot.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-oral/` | `~/.claude/skills/icsoc-oral/` |
| Codex | `.agents/skills/icsoc-oral/` | `~/.agents/skills/icsoc-oral/` |
| Antigravity | `.agents/skills/icsoc-oral/` | `~/.gemini/config/skills/icsoc-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
