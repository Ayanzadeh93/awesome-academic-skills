# issre-poster

Use when asked about posters at ISSRE: the call text describes no poster track, only Fast Abstracts and Project Highlights as two-page lightly reviewed articles for early ideas. Says what is and is not stated. Does not invent a poster process.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-poster/` | `~/.claude/skills/issre-poster/` |
| Codex | `.agents/skills/issre-poster/` | `~/.agents/skills/issre-poster/` |
| Antigravity | `.agents/skills/issre-poster/` | `~/.gemini/config/skills/issre-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
