# esem-poster

Use when designing a poster for ESEM, for an emerging results paper or another track that uses posters: the question, the method at a glance, the headline plot and a spoken tour. Does not assume a board size or which tracks use posters, which the technical call does not state.

Venue: **ESEM** (Empirical software engineering and measurement).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esem-poster/` | `~/.claude/skills/esem-poster/` |
| Codex | `.agents/skills/esem-poster/` | `~/.agents/skills/esem-poster/` |
| Antigravity | `.agents/skills/esem-poster/` | `~/.gemini/config/skills/esem-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esem/skills/esem-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esem/skills/esem-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esem/skills/esem-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track and to follow that page when they disagree.
