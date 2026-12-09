# ecai-workflow

Use when scheduling an ECAI 2027 submission: abstract and full-paper deadlines, author freeze, reciprocal reviewer, two-phase review, the author response window and camera-ready. Assigns owners and dates. Does not write sections.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-workflow/` | `~/.claude/skills/ecai-workflow/` |
| Codex | `.agents/skills/ecai-workflow/` | `~/.agents/skills/ecai-workflow/` |
| Antigravity | `.agents/skills/ecai-workflow/` | `~/.gemini/config/skills/ecai-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
