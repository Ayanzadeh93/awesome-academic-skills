# islped-poster

Use when asked about posters at ISLPED: the 2026 call describes no poster track, and the nearest routes are the Low Power Design Contest demo session and the Women in Technology Showcase listed on the home page. This skill says what is and is not stated. Does not invent a poster track.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-poster/` | `~/.claude/skills/islped-poster/` |
| Codex | `.agents/skills/islped-poster/` | `~/.agents/skills/islped-poster/` |
| Antigravity | `.agents/skills/islped-poster/` | `~/.gemini/config/skills/islped-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
