# ecai-poster

Use when designing the poster for an ECAI paper, including the combined poster and spotlight format: one claim, one figure, a spoken tour. Does not assume a board size or printing service.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-poster/` | `~/.claude/skills/ecai-poster/` |
| Codex | `.agents/skills/ecai-poster/` | `~/.agents/skills/ecai-poster/` |
| Antigravity | `.agents/skills/ecai-poster/` | `~/.gemini/config/skills/ecai-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
