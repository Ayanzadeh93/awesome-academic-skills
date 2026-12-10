# icst-poster

Use when designing a poster for ICST: for the Posters track, a companion to a research talk or a New Ideas and Emerging Results paper. One claim, one figure and a spoken tour. Does not assume a board size, which the call does not state.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-poster/` | `~/.claude/skills/icst-poster/` |
| Codex | `.agents/skills/icst-poster/` | `~/.agents/skills/icst-poster/` |
| Antigravity | `.agents/skills/icst-poster/` | `~/.gemini/config/skills/icst-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
