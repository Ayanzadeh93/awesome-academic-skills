# er-poster

Use when preparing an ER poster or demo: the 5-page CEURART paper, due 28 July 2026, with preliminary results, a maturity statement, links and a screencast for demos, a one-minute teaser, mandatory physical presence and best poster and demo awards. Does not design the poster.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-poster/` | `~/.claude/skills/er-poster/` |
| Codex | `.agents/skills/er-poster/` | `~/.agents/skills/er-poster/` |
| Antigravity | `.agents/skills/er-poster/` | `~/.gemini/config/skills/er-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
