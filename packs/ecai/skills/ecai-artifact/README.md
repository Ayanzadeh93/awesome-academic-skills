# ecai-artifact

Use when releasing code, models or data for an ECAI paper, anonymously for review and publicly after acceptance. Does not claim an ECAI artifact evaluation or badges exist.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-artifact/` | `~/.claude/skills/ecai-artifact/` |
| Codex | `.agents/skills/ecai-artifact/` | `~/.agents/skills/ecai-artifact/` |
| Antigravity | `.agents/skills/ecai-artifact/` | `~/.gemini/config/skills/ecai-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
