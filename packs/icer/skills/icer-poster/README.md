# icer-poster

Use when designing a poster for ICER: for the Lightning Talks and Posters track, a work-in-progress poster or a companion to a research talk. One finding, one figure and a spoken tour. Does not assume a board size, which the call does not state.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-poster/` | `~/.claude/skills/icer-poster/` |
| Codex | `.agents/skills/icer-poster/` | `~/.agents/skills/icer-poster/` |
| Antigravity | `.agents/skills/icer-poster/` | `~/.gemini/config/skills/icer-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
