# itcs-poster

Use when an ITCS programme asks for a poster. The 2027 page describes no poster session, so this gives a one-page layout for a theory result as advice and tells you to follow the organizers. Does not state a poster size, and does not treat Graduating bits as a poster.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-poster/` | `~/.claude/skills/itcs-poster/` |
| Codex | `.agents/skills/itcs-poster/` | `~/.agents/skills/itcs-poster/` |
| Antigravity | `.agents/skills/itcs-poster/` | `~/.gemini/config/skills/itcs-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
