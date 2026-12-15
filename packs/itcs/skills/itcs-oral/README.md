# itcs-oral

Use when preparing the ITCS talk: an in-person presentation by at least one registered author, a 20 to 25 minute pre-recorded talk uploaded for online posting, and the 2 to 3 minute Graduating bits session. The page gives no live-talk length. Does not state one.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-oral/` | `~/.claude/skills/itcs-oral/` |
| Codex | `.agents/skills/itcs-oral/` | `~/.agents/skills/itcs-oral/` |
| Antigravity | `.agents/skills/itcs-oral/` | `~/.gemini/config/skills/itcs-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
